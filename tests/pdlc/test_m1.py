import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.pdlc import Invalid, decode
from tools.pdlc import m1


def stream(sid, text):
    events = [("step_start", {}), ("text", {"text": text}), ("step_finish", {"reason": "stop"})]
    return b"\n".join(json.dumps(dict(type=k, sessionID=sid,
        part=dict(sessionID=sid, **part))).encode() for k, part in events)


class Boundary(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.root = self.folder / "_bmad-output/initiative-synthetic-labels"
        self.review = decode((m1.FIXTURE / "case.json").read_bytes())["review"]
        for key in ("history", "attestation", "context"):
            self.review.pop(key)
        self.review["leak"] = None
        for item in self.review["safety"].values():
            item.setdefault("justification", "Synthetic test rationale")
        self.author = "ses_author"
        self.reviewer = "ses_reviewer"
        self.tools = {"bash": False, "read": False, "edit": False, "task": False}
        self.commands = []
        self.mock_run = self.enterContext(patch.object(subprocess, "run", side_effect=self.cli))
        self.confirm = self.enterContext(patch.object(m1, "confirm", return_value=True))
        self.enterContext(patch("builtins.print"))

    def cli(self, args, **kw):
        self.commands.append(args[1])
        self.assertFalse(kw["shell"])
        self.assertTrue(kw["timeout"])
        self.assertEqual(kw["env"]["OPENCODE_DISABLE_PROJECT_CONFIG"], "1")
        self.assertEqual(json.loads(kw["env"]["OPENCODE_PERMISSION"]), {"*": "deny"})
        self.assertNotIn("--continue", args)
        self.assertNotIn("--session", args)
        if args[1] == "debug":
            raw = json.dumps(dict(name=m1.AGENT, mode="primary", tools=self.tools,
                                  model=dict(providerID="test", modelID="model"))).encode()
        elif kw["cwd"].name == "author":
            self.marker = kw["input"].decode().split()[3].rstrip(".")
            raw = stream(self.author, (m1.FIXTURE / "handoff.md").read_text())
        else:
            prompt = kw["input"].decode()
            self.assertNotIn(self.marker, prompt)
            self.assertNotIn(self.author, prompt)
            packet = json.loads(prompt.removeprefix(m1.REVIEW))
            self.assertEqual(set(packet), {"artifacts", "history", "candidate", "rubric", "policy"})
            self.assertEqual(set(packet["artifacts"]), set(m1.ARTIFACTS))
            if self.review["candidate"] != "old":
                self.review["candidate"] = packet["candidate"]
                self.review["findings"]["F-01"]["candidate"] = packet["candidate"]
            raw = stream(self.reviewer, json.dumps(self.review))
        return subprocess.CompletedProcess(args, 0, raw, b"")

    def exercise(self):
        return m1.trial(self.folder, "fake", "test/model")

    def status(self):
        return m1.gate(self.root, "status", None, None)

    def test_real_gate_with_simulated_transport_and_owner(self):
        self.assertTrue(self.exercise())
        self.assertEqual(self.commands, ["debug", "run", "debug", "run"])
        self.assertEqual(self.confirm.call_count, 2)
        self.assertTrue(self.status()["authorized"])
        self.assertEqual(self.status()["generation"], 4)
        self.assertEqual(self.status()["phase"], "Requirements")

    def test_tool_access_prevents_even_author_call(self):
        self.tools["bash"] = True
        with self.assertRaises(Invalid):
            self.exercise()
        self.assertEqual(self.commands, ["debug"])

    def test_same_session(self):
        self.reviewer = self.author
        with self.assertRaises(Invalid):
            self.exercise()
        self.confirm.assert_not_called()

    def test_marker_exposure(self):
        self.review["leak"] = "exposed"
        with self.assertRaises(Invalid):
            self.exercise()
        self.confirm.assert_not_called()

    def test_stale_candidate(self):
        self.review["candidate"] = "old"
        with self.assertRaises(Invalid):
            self.exercise()
        self.assertFalse(self.status()["authorized"])

    def test_review_cannot_inject_approval(self):
        self.review["approval"] = True
        with self.assertRaises(Invalid):
            self.exercise()
        self.confirm.assert_not_called()

    def test_interrupted_and_tool_streams(self):
        raw = stream("ses_test", "yes")
        for bad in [raw.splitlines()[0], raw.replace(b'"stop"', b'"length"'),
                    raw.replace(b'"text"', b'"tool_use"'), raw + b"\n" + raw,
                    raw.replace(b"ses_test", b"ses_else", 1)]:
            with self.assertRaises(Invalid):
                m1.parse_stream(bad)

    def test_no_attestation_without_observation(self):
        self.confirm.return_value = False
        with self.assertRaises(Invalid):
            self.exercise()
        self.assertFalse((self.root / "_pdlc/input/attestation.json").exists())
        self.assertEqual(self.status()["state"], "submitted")

    def test_rejection_stops_before_decision(self):
        self.review["verdict"] = "rejected"
        self.assertFalse(self.exercise())
        self.assertEqual(self.status()["state"], "blocked")
        self.assertEqual(self.confirm.call_count, 1)

    def test_failed_safety_blocks_even_accepted(self):
        self.review["safety"]["money"]["verdict"] = "fail"
        self.assertFalse(self.exercise())
        self.assertFalse(self.status()["authorized"])

    def test_declined_confirmation(self):
        self.confirm.side_effect = [True, False]
        with self.assertRaises(Invalid):
            self.exercise()
        self.assertEqual(self.status()["state"], "reviewed")
        self.assertFalse(self.status()["authorized"])

    def test_changed_after_display(self):
        def change(message, answer):
            if answer.startswith("ADVANCE"):
                (self.root / "_pdlc/input/handoff.md").write_bytes(b"changed")
            return True

        self.confirm.side_effect = change
        with self.assertRaises(m1.Denied):
            self.exercise()
        self.assertFalse(self.status()["authorized"])

    def test_redirected_input(self):
        with patch.object(m1.sys.stdin, "isatty", return_value=False), \
             patch.object(m1.shutil, "which", return_value="fake"):
            self.assertEqual(m1.main(), 2)
        self.mock_run.assert_not_called()

    def test_no_unsupported_safety_claim(self):
        del self.review["safety"]["access"]["justification"]
        with self.assertRaises(Invalid):
            self.exercise()
        self.confirm.assert_not_called()

    def test_timeout(self):
        self.mock_run.side_effect = subprocess.TimeoutExpired("fake", 300)
        with self.assertRaises(subprocess.TimeoutExpired):
            self.exercise()
        self.confirm.assert_not_called()

    def test_permission_preflight_checks_reviewer_too(self):
        def change_tools(args, **kwargs):
            if kwargs["cwd"].name == "reviewer":
                self.tools["read"] = True
            return self.cli(args, **kwargs)
        self.mock_run.side_effect = change_tools
        with self.assertRaises(Invalid):
            self.exercise()
        self.assertEqual(self.commands, ["debug", "run", "debug"])
        self.confirm.assert_not_called()


@unittest.skipIf(os.name == "nt", "POSIX stand-in executable")
class Transport(unittest.TestCase):
    def test_real_pipes_distinct_directories_without_provider(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            binary = root / "stand-in"
            binary.write_text("""#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
config = json.loads(os.environ['OPENCODE_CONFIG_CONTENT'])
assert config['agent']['pdlc-m1']['permission'] == {'*': 'deny'}
assert not os.getenv('OPENCODE_SESSION_ID')
if sys.argv[1] == 'debug':
    print(json.dumps(dict(name='pdlc-m1',mode='primary',tools={'bash':False},
                          model={'providerID':'test','modelID':'model'})))
else:
    assert sys.argv[1:] == ['run','--agent','pdlc-m1','--model','test/model','--format','json']
    assert not list(Path.cwd().iterdir())
    prompt = sys.stdin.read()
    sid = 'ses_' + Path.cwd().name
    for kind in ['step_start', 'text', 'step_finish']:
        print(json.dumps(dict(type=kind, sessionID=sid,
            part=dict(sessionID=sid, text=prompt, reason='stop'))))
""")
            binary.chmod(0o700)
            with patch.dict(os.environ, OPENCODE_SESSION_ID="inherited"):
                for role in ("author", "reviewer"):
                    result = m1.invoke(str(binary), "test/model", root / role, role)
                    self.assertEqual(result, ("ses_" + role, role))


class OpenCode2(unittest.TestCase):
    def test_npm_windows(self):
        with tempfile.TemporaryDirectory() as tmp:
            prefix = Path(tmp).resolve() / "npm path"
            package = prefix / "node_modules/@opencode/cli"
            native = package / "bin/opencode.exe"
            native.parent.mkdir(parents=True)
            native.touch()
            (package / "package.json").write_text('{"name":"@opencode/cli"}')
            with patch.object(m1.shutil, "which", side_effect=[None, str(prefix / "opencode.cmd")]):
                self.assertEqual(m1.executable(True), str(native))

    def test_shim_alone_refused(self):
        with patch.object(m1.shutil, "which", side_effect=[None, "missing/opencode.cmd"]):
            self.assertIsNone(m1.executable(True))

    def test_version(self):
        with patch.object(subprocess, "run") as run:
            run.return_value = subprocess.CompletedProcess([], 0, b"opencode v2.5.1\r\n")
            self.assertEqual(m1.cli_major("fake"), 2)

    def test_browser_denials_after_blanket_deny(self):
        browser = dict(action="browser", resource="*", effect="deny")
        agent = dict(id=m1.AGENT, name=m1.AGENT, mode="primary",
                     model=dict(providerID="test", id="model"))
        def check(rules):
            m1.check_agent(json.dumps([dict(agent, permissions=rules)]), "test/model", 2)
        check([dict(browser, effect="allow"), m1.DENY, browser, dict(browser, action="skill")])
        for rules in ([], [browser], [m1.DENY, dict(browser, effect="ask"), browser],
                      [m1.DENY, dict(browser, effect="allow"), browser],
                      [m1.DENY, {"effect": "deny"}]):
            with self.subTest(rules=rules), self.assertRaises(Invalid):
                check(rules)

    def test_private_server_and_permission_order(self):
        agent = dict(id=m1.AGENT, name=m1.AGENT, mode="primary", permissions=[m1.DENY],
                     model=dict(providerID="test", id="model"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(subprocess, "run") as run:
            cwd = Path(tmp) / "trial"
            run.side_effect = [subprocess.CompletedProcess([], 0, raw, b"") for raw in
                               (json.dumps([agent]).encode(), stream("ses_new", "done"))]
            self.assertEqual(m1.invoke("fake", "test/model", cwd, "hello", 2), ("ses_new", "done"))
            self.assertEqual(run.call_args_list[0].args[0], ["fake", "debug", "agents", "--standalone"])
            self.assertIn("--standalone", run.call_args.args[0])
            config = decode((cwd / "opencode.json").read_bytes())
            self.assertEqual(config["agents"][m1.AGENT]["permissions"], [m1.DENY])
        agent["permissions"].append(dict(action="bash", resource="*", effect="allow"))
        with self.assertRaises(Invalid):
            m1.check_agent(json.dumps([agent]), "test/model", 2)

    def test_preflight_never_runs_model(self):
        info = dict(id=m1.AGENT, name=m1.AGENT, mode="primary", permissions=[m1.DENY],
                    model=dict(providerID="test", id="model"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(subprocess, "run") as run:
            run.return_value = subprocess.CompletedProcess([], 0, json.dumps([info]).encode(), b"")
            m1.invoke("fake", "test/model", Path(tmp) / "author", None, 2)
            self.assertEqual(run.call_count, 1)
            self.assertEqual(run.call_args.args[0][1], "debug")

    def test_redacted_diagnostics(self):
        for stage, code, out, err, hint in [
                ("run", 1, b'{"type":"error","message":"HTTP 429 PRIVATE"}', b"", "rate limit"),
                ("debug", 0, b"", b"Falling back PRIVATE", "fallback warning"),
                ("debug", 1, b"", b"PRIVATE", "unknown")]:
            with self.assertRaises(ValueError) as ctx:
                m1.check_process(subprocess.CompletedProcess([], code, out, err), stage)
            message = str(ctx.exception)
            self.assertIn(stage, message)
            self.assertIn(hint, message)
            self.assertIn(f"exit {code}", message)
            self.assertNotIn("PRIVATE", message)

    def test_no_rate_or_auth_signal_from_metadata(self):
        event = dict(type="error", timestamp=1797429401403, sessionID="ses_429",
                     error=dict(message="trace id 429", data={"requestID": "403"}))
        with self.assertRaisesRegex(ValueError, "signals: unknown"):
            m1.check_process(subprocess.CompletedProcess([], 1, json.dumps(event).encode(),
                                                        b"path 429"), "run")

    def test_zero_exit_error_and_structured_status(self):
        for code, signal in [(429, "rate limit"), ("401", "authentication/access"), (503, "status 503")]:
            event = dict(type="error", error={"data": {"statusCode": code, "message": "PRIVATE"}})
            with self.assertRaisesRegex(ValueError, signal) as caught:
                m1.check_process(subprocess.CompletedProcess([], 0, json.dumps(event).encode(), b""), "run")
            self.assertNotIn("PRIVATE", str(caught.exception))

    def test_provider_identity_is_scoped(self):
        with patch.dict(os.environ, OPENCODE_API_KEY="test-only", OPENCODE_DISABLE_FREE_MODELS="1",
                        OPENCODE_SESSION_ID="session", OPENCODE_CONFIG="custom", OPENCODE_SERVER="remote"):
            env = m1.session_env("opencode/example")
            self.assertEqual(env["OPENCODE_API_KEY"], "test-only")
            self.assertEqual(env["OPENCODE_DISABLE_FREE_MODELS"], "1")
            for name in ("OPENCODE_SESSION_ID", "OPENCODE_CONFIG", "OPENCODE_SERVER"):
                self.assertNotIn(name, env)
            self.assertNotIn("OPENCODE_API_KEY", m1.session_env("other/example"))

    def test_v2_process_auth_isolation_and_redaction(self):
        """Exercise real pipes with a Python double of the v2 CLI, including Windows."""
        import sys
        run = subprocess.run
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            script = root / "fake CLI.py"
            script.write_text("""import json, os, sys
from pathlib import Path
cfg = Path("opencode.json").read_text()
assert "test-only" not in cfg
assert "OPENCODE_SESSION_ID" not in os.environ
assert Path(os.environ["XDG_CONFIG_HOME"]) == Path.cwd() / "config"
assert sys.argv[-1] == "--standalone"
if sys.argv[1] == "debug":
    agent = json.loads(cfg)["agents"]["pdlc-m1"]
    provider, model = agent["model"].split("/", 1)
    agent.update(id="pdlc-m1", name="pdlc-m1", model=dict(providerID=provider, id=model))
    print(json.dumps([agent]))
else:
    assert sys.argv[1:4] == ["run", "--agent", "pdlc-m1"]
    if os.getenv("OPENCODE_API_KEY") != "test-only":
        print(json.dumps(dict(type="error", timestamp=1429000,
                              error=dict(statusCode=401, message="PRIVATE"))))
        sys.exit(1)
    sid = "ses_" + Path.cwd().name
    prompt = sys.stdin.buffer.read().decode("utf-8")
    for kind in ["step_start", "text", "step_finish"]:
        print(json.dumps(dict(type=kind, sessionID=sid,
                              part=dict(sessionID=sid, text=prompt, reason="stop"))))
""")
            def launch(args, **kwargs):
                return run([sys.executable, "-I", str(script), *args[1:]], **kwargs)

            with patch.object(subprocess, "run", side_effect=launch), patch.dict(
                    os.environ, OPENCODE_SESSION_ID="inherited", OPENCODE_API_KEY="test-only"):
                for role in ("author", "reviewer"):
                    result = m1.invoke("fake", "opencode/test", root / role, "test — " + role, 2)
                    self.assertEqual(result, ("ses_" + role, "test — " + role))
                del os.environ["OPENCODE_API_KEY"]
                with self.assertRaisesRegex(ValueError, "authentication/access") as caught:
                    m1.invoke("fake", "opencode/test", root / "missing", "example", 2)
                self.assertNotIn("rate limit", str(caught.exception))
                self.assertNotIn("PRIVATE", str(caught.exception))

    def test_only_one_same_turn_rate_limit_recovery(self):
        start, text, stop = map(json.loads, stream("ses_one", "done").splitlines())
        for event in (start, text, stop):
            event["part"]["messageID"] = "msg_a"
        retry = dict(type="retry", attempt=2, messageID="msg_a", sessionID="ses_one",
                     error=dict(type="provider.rate-limit", status=429))

        def parse(*events):
            return m1.parse_stream(b"\n".join(json.dumps(e).encode() for e in events))

        self.assertEqual(parse(start, retry, text, stop), ("ses_one", "done"))
        for events in [(start, retry), (start, text, retry, stop), (start, retry, retry, text, stop),
                       (start, dict(retry, messageID="msg_b"), text, stop),
                       (start, dict(retry, sessionID="ses_two"), text, stop),
                       (start, dict(retry, error={"status": 401}), text, stop),
                       (start, retry, dict(text, type="tool_use"), stop),
                       (start, retry, text, dict(stop, part=dict(stop["part"], messageID="msg_b")))]:
            with self.assertRaises(Invalid):
                parse(*events)
