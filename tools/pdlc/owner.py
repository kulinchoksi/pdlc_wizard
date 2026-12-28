"""Single-use local owner form. Only the Wizard journal can persist decisions."""
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import secrets
import time
from urllib.parse import parse_qs
import webbrowser

from . import b1, require, viewer


class Cancelled(Exception):
    pass


def options(issues, last, risk, bundle):
    actions = ["REJECT"]
    if not last:
        actions.extend(["RETURN", "CHALLENGE"])
    if not issues:
        actions.append(("ACCEPT-RISK " if risk else "APPROVE ") + bundle[:10])
    return actions


def parse(data, actions, questions, bundle):
    """Reconstruct choices from trusted questions. Never accept client-supplied gate results."""
    def field(key):
        value = data.get(key, "").strip()
        require(value and len(value) <= 2000 and value.isprintable(), "Check " + key)
        return value

    action = field("action")
    if action == "PAUSE":
        return None
    require(action in actions, "Unavailable decision")
    verb = action.split()[0]
    if verb in ("APPROVE", "ACCEPT-RISK", "OVERRIDE"):
        require(field("confirmation") == action, "Type the exact approval phrase")
    reason = "" if verb in ("APPROVE", "ANSWERS") else field("reason")
    answers = []
    if verb in ("RETURN", "ANSWERS"):
        for i, q in enumerate(questions):
            choice = field(f"choice{i}")
            require(choice in ("A", "B", "CUSTOM", "DEFER"), "Select an answer")
            answer = {"A": q["recommended"], "B": q["alternative"], "DEFER": "Deferred"}.get(choice)
            answers.append(dict(choice=choice, answer=answer or field(f"custom{i}"),
                                reason=q["rationale"] if choice == "A" else field(f"why{i}"),
                                question=q["question"], owner=b1.OWNER))
            if choice == "DEFER":
                break
    return dict(action=verb, reason=reason, bundle=bundle, owner=b1.OWNER), answers


def form(actions, questions, error, scope="Requirements"):
    out = ['<section id="decision"><h2>Owner decision</h2>',
           f'<p>Synthetic {escape(scope)} only. Choose Pause to leave this step unsaved.</p>']
    if error:
        out.append(f'<p role="alert" class="alert">{escape(error)}. Go back in your browser to correct the form.</p>')
    out.append('<form method="post" autocomplete="off">')
    labels = {"RETURN": "Return for revision", "CHALLENGE": "Challenge this review",
              "REJECT": "Reject and end this case", "ANSWERS": "Record remaining answers"}
    for action in actions:
        label = labels.get(action, action)
        out.append(f'<label><input type="radio" required name="action" value="{action}"> {label}</label>')
    if any(" " in a for a in actions):
        out.append('<label>For approval, type the full phrase above <input name="confirmation"></label>')
    if "ANSWERS" not in actions:
        out.append('<label>Reason and any follow-up owner (required except for APPROVE)'
                   '<input name="reason" maxlength="2000"></label>')
    if questions and ("RETURN" in actions or "ANSWERS" in actions):
        out.append('<h3>Clarifications</h3><p>Answer only for a revision. Deferring pauses at that question.</p>')
        for i, q in enumerate(questions):
            out.append(f'<fieldset><legend>{i+1}. {escape(q["question"])}</legend>')
            for key, text in (("A", "Recommended · " + q["recommended"]), ("B", q["alternative"]),
                              ("CUSTOM", "My answer"), ("DEFER", "Defer")):
                out.append(f'<label><input type="radio" name="choice{i}" value="{key}"> {escape(text)}</label>')
                if key == "A":
                    out.append(f'<p>Why · {escape(q["rationale"])}</p>')
            out.append(f'<label>My answer, if selected<input name="custom{i}"></label>'
                       f'<label>Reason for alternative or custom answer, or owner and revisit condition for deferral'
                       f'<input name="why{i}"></label></fieldset>')
    out.append('<button>Submit decision</button></form><form method="post">'
               '<button name="action" value="PAUSE">Pause</button></form></section>')
    return "".join(out)


def exchange(page, validate, check, *, launch=None, timeout=900):
    """One unguessable route, one accepted POST, no filesystem or network routes."""
    path = "/" + secrets.token_urlsafe(32)
    result = []

    class Handler(BaseHTTPRequestHandler):
        timeout = 3

        def log_message(self, *args):
            pass

        def allowed(self):
            return self.path == path and self.headers.get("Host") == host

        def reply(self, body):
            raw = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "same-origin")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; "
                             "form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if not self.allowed():
                return self.send_error(404)
            self.reply(page(""))

        def do_POST(self):
            if not self.allowed() or self.headers.get("Origin") != origin:
                return self.send_error(403)
            length = self.headers.get("Content-Length", "")
            if (not length.isdecimal() or len(length) > 6 or int(length) > 250000
                    or self.headers.get_content_type() != "application/x-www-form-urlencoded"):
                return self.send_error(400)
            raw = self.rfile.read(int(length))
            try:
                require(len(raw) == int(length), "Incomplete request")
                fields = parse_qs(raw.decode(), keep_blank_values=True, strict_parsing=True,
                                  errors="strict", max_num_fields=32)
                require(all(len(v) == 1 for v in fields.values()), "Duplicate fields")
                value = validate({k: v[0] for k, v in fields.items()})
            except ValueError as exc:
                return self.reply(page(str(exc)))
            try:
                check()
            except (ValueError, OSError, KeyError) as exc:
                result.append(exc)
                return self.reply("Evidence changed. No decision submitted. Return to Wizard.")
            result.append(value)
            self.reply("Return to Wizard to check the saved result. You can close this tab.")

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        host = f"127.0.0.1:{server.server_port}"
        origin = "http://" + host
        server.timeout = 0.5
        deadline = time.monotonic() + timeout
        if not (launch or webbrowser.open)(origin + path):
            raise Cancelled
        while not result and time.monotonic() < deadline:
            server.handle_request()
    if not result or result[0] is None:
        raise Cancelled
    if isinstance(result[0], Exception):
        raise result[0]
    return result[0]


def collect(log, actions, questions, bundle):
    saved, version = viewer.current(log)
    html = viewer.page(saved, version).replace("form-action 'none'", "form-action 'self'", 1)
    html = html.replace("Read-only snapshot", "Owner decision", 1).replace(
        "Reopen Review.cmd after changes", "Submit below or pause", 1)
    html = html.replace("Recheck with P4.cmd VIEW after changes", "Submit below or pause", 1)
    html = html.replace("<nav>", '<nav><a href="#decision">Decide</a>', 1)
    html = html.replace("</style>", """
    label {display:block;padding:.55rem 0;cursor:pointer}
    input:not([type=radio]) {display:block;width:100%;padding:.6rem;font:inherit}
    fieldset {margin:1rem 0;border:1px solid #ccd8df;min-width:0}
    legend {font-weight:bold}
    button {background:#006859;color:white;border:none;font:inherit;padding:.6rem 1rem;
            border-radius:.4rem;margin:.5rem 0;cursor:pointer}
    </style>""", 1)

    def page(error):
        scope = log.context["phase"]
        if log.context.get("unified"):
            scope += " · " + saved.summary(next((v for k, _, v in reversed(saved.events) if k == "review"), None))
        elif scope in ("Options", "Design", "Planning"):
            scope += " · " + saved.outcome
        panel = form(actions, questions, error, scope)
        if error:
            return html.replace("<main>", "<main>" + panel, 1)
        return html.replace('<section id="changes">', panel + '<section id="changes">', 1)

    print("Review and decide in your browser. Pause there or press Ctrl+C here. Expires in 15 minutes.")
    return exchange(page, lambda data: parse(data, actions, questions, bundle), log.check)
