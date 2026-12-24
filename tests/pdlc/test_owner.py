"""Offline browser decision tests using scripted agents and a loopback client."""
from threading import Thread
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlencode
import unittest
from unittest.mock import patch

from tools.pdlc import owner as o, wizard as w, Invalid
import test_viewer as fixtures


class Owner(unittest.TestCase):
    def setUp(self):
        self.v = fixtures.Viewer()
        self.v.setUp()
        self.addCleanup(self.v.doCleanups)

    def trial(self, *commands):
        return self.v.t.trial(self.v.agent, *commands)

    def test_return_then_approve(self):
        def exchange(page, validate, check):
            html = page("")
            check()
            if "Recommended · One" in html:
                self.assertNotIn('value="APPROVE ', html)
                self.assertIn("Why · Limit", html)
                return validate(dict(action="RETURN", reason="Clarify", choice0="A"))
            action = html.split('value="APPROVE ')[1][:10]
            phrase = "APPROVE " + action
            return validate(dict(action=phrase, confirmation=phrase))
        with patch.object(o, "exchange", exchange):
            self.assertIn("Approved", self.trial("OBSERVED", "BROWSER", "OBSERVED", "BROWSER"))
        self.assertIn("Owner approved", self.v.render())

    def test_defer_resume(self):
        replies = iter([dict(action="RETURN", reason="Fix", choice0="DEFER", why0="Ask HR"),
                        dict(action="ANSWERS", choice0="CUSTOM", custom0="Two", why0="Policy")])
        with patch.object(o, "exchange", lambda page, validate, check: validate(next(replies))):
            self.assertIn("Deferred", self.trial("OBSERVED", "BROWSER"))
            self.assertIn("Approved", self.trial("BROWSER", "OBSERVED", "SIGN"))
        self.assertIn("Policy", self.v.render())

    def test_policy(self):
        bundle = "a"*64
        phrase = "ACCEPT-RISK " + bundle[:10]
        self.assertEqual(o.options(["unsafe money"], True, False, bundle), ["REJECT"])
        actions = o.options([], False, True, bundle)
        for data in [dict(action="APPROVE"), dict(action=phrase, confirmation=phrase),
                     dict(action=phrase, reason="ok", confirmation="wrong"), dict(action="RETURN")]:
            with self.assertRaises(Invalid):
                o.parse(data, actions, [], bundle)
        for act in ("CHALLENGE", "REJECT", phrase):
            event, _ = o.parse(dict(action=act, reason="Check", confirmation=phrase), actions, [], bundle)
            self.assertEqual(event["action"], act.split()[0])
            self.assertEqual(event["bundle"], bundle)

    def test_loopback(self):
        statuses = []
        def client(url):
            origin = url.rsplit("/", 1)[0]
            for source, action in [("https://example.org", "REJECT"), (origin, "APPROVE"),
                                   (origin, "REJECT")]:
                req = Request(url, urlencode(dict(action=action, reason="Fix")).encode(), {"Origin": source})
                try:
                    with urlopen(req, timeout=3) as response:
                        statuses.append(response.read().decode())
                except HTTPError as e:
                    statuses.append(e.code)
        def start(url):
            self.thread = Thread(target=client, args=(url,), daemon=True)
            self.thread.start()
            return True
        result = o.exchange(lambda error: error, lambda d: o.parse(d, ["REJECT"], [], "bundle"),
                            lambda: None, launch=start, timeout=5)
        self.thread.join(4)
        self.assertEqual(result[0]["action"], "REJECT")
        self.assertEqual(statuses[:2], [403, "Unavailable decision"])

    def test_stale_snapshot(self):
        def exchange(page, validate, check):
            event = validate(dict(action="REJECT", reason="Check"))
            (self.v.t.folder / "unexpected.json").write_text("{}")
            check()
            return event
        with patch.object(o, "exchange", exchange), self.assertRaisesRegex(Invalid, "Evidence changed"):
            self.trial("OBSERVED", "BROWSER")
        self.assertFalse(list(self.v.t.folder.glob("*decision.json")))

    def test_cancel(self):
        with patch.object(o.webbrowser, "open", return_value=False), self.assertRaises(o.Cancelled):
            self.trial("OBSERVED", "BROWSER")
        self.assertFalse(list(self.v.t.folder.glob("*decision.json")))

    def test_alternative(self):
        q = dict(question="Which?", alternative="Two", recommended="One", rationale="Cost")
        data = dict(action="ANSWERS", choice0="B", custom0="override")
        with self.assertRaises(Invalid):
            o.parse(data, ["ANSWERS"], [q], "x")
        _, answers = o.parse(dict(data, why0="Volume"), ["ANSWERS"], [q], "x")
        self.assertEqual(answers[0]["answer"], "Two")
