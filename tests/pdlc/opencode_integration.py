"""Opt-in M1 transport test. Supply an approved 2.5.1 binary, never an account."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch

from tools.pdlc import m1


class LocalProvider(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.calls.append(body)
        prompt = body["messages"][-1]["content"]
        if self.server.unauthorized:
            self.send_response(401)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"error":{"message":"PRIVATE invalid API key","code":"invalid_api_key"}}')
            return
        if self.server.limit:
            self.server.limit = False
            self.send_response(429)
            self.send_header("Content-Type", "application/json")
            self.send_header("Retry-After", "1")
            self.end_headers()
            self.wfile.write(b'{"error":{"message":"test limit","code":"rate_limit_exceeded"}}')
            return

        answer = "PDLC_TEST_OK"
        if prompt.startswith("Private author marker"):
            answer = (m1.FIXTURE / "handoff.md").read_text(encoding="utf8")
        elif prompt.startswith(m1.REVIEW):
            packet = json.loads(prompt.removeprefix(m1.REVIEW))
            review = m1.decode((m1.FIXTURE / "case.json").read_bytes())["review"]
            for key in ("history", "attestation", "context"):
                del review[key]
            review.update(leak=None, candidate=packet["candidate"])
            review["findings"]["F-01"]["candidate"] = packet["candidate"]
            for item in review["safety"].values():
                item.setdefault("justification", "Synthetic fixture only")
            answer = json.dumps(review)
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for delta, reason in [({"role": "assistant", "content": answer}, None), ({}, "stop")]:
            chunk = dict(id="chatcmpl-test", object="chat.completion.chunk", created=1234567890,
                         model="probe", choices=[dict(index=0, delta=delta, finish_reason=reason)])
            self.wfile.write(("data: " + json.dumps(chunk) + "\n\n").encode())
        self.wfile.write(b"data: [DONE]\n\n")


class RealCLI(unittest.TestCase):
    def test_local_provider(self):
        binary = str(Path(os.environ["M1_TEST_CLI"]).resolve(strict=True))
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        root = Path(tmp).resolve()
        proxy = "http://127.0.0.1:1"
        env = dict(HOME=tmp, TMPDIR=tmp, PATH=os.defpath, LANG="C.UTF-8",
                   HTTP_PROXY=proxy, HTTPS_PROXY=proxy, NO_PROXY="127.0.0.1,localhost",
                   M1_LOCAL_ONLY="synthetic", OPENCODE_DISABLE_AUTOUPDATE="1")
        self.enterContext(patch.dict(os.environ, env, clear=True))
        version = subprocess.check_output([binary, "--version"], cwd=root, timeout=20)
        self.assertEqual(version.strip(), b"opencode v2.5.1")
        server = self.enterContext(ThreadingHTTPServer(("127.0.0.1", 0), LocalProvider))
        server.calls = []
        server.unauthorized = False
        server.limit = False
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        model = "localtest/probe"
        provider = dict(env=["M1_LOCAL_ONLY"], package="@opencode/ai/providers/openai-compatible",
                        settings=dict(baseURL=f"http://127.0.0.1:{server.server_port}/v1"),
                        models=dict(probe=dict(modelID="probe")))
        config = dict(model=model, providers=dict(localtest=provider))
        (root / "opencode.json").write_text(json.dumps(config), encoding="utf8")

        direct = subprocess.check_output([binary, "run", "--model", model, "--format", "json",
                                          "--standalone", "Reply PDLC_TEST_OK"], cwd=root, timeout=45)
        self.assertEqual(m1.parse_stream(direct)[1], "PDLC_TEST_OK")
        print("Direct CLI requests including auto-title:", len(server.calls))
        server.calls.clear()
        with patch.object(m1, "confirm", return_value=True) as simulated, patch.object(m1, "show"):
            self.assertTrue(m1.trial(root, binary, model, 2))
            self.assertEqual(simulated.call_count, 2)
        self.assertEqual(len(server.calls), 2)
        author, reviewer = server.calls
        self.assertFalse(author.get("tools") or reviewer.get("tools"))
        marker = author["messages"][-1]["content"].split()[3].rstrip(".")
        self.assertNotIn(marker, json.dumps(reviewer))
        self.assertTrue(reviewer["messages"][-1]["content"].startswith(m1.REVIEW))
        server.limit = True
        result = m1.invoke(binary, model, root / "retry", "Reply PDLC_TEST_OK", 2)
        self.assertEqual(result[1], "PDLC_TEST_OK")
        self.assertEqual(len(server.calls), 4)
        server.unauthorized = True
        with self.assertRaisesRegex(ValueError, "authentication/access") as caught:
            m1.invoke(binary, model, root / "unauthorized", "Reply PDLC_TEST_OK", 2)
        self.assertNotIn("PRIVATE", str(caught.exception))
        self.assertEqual(len(server.calls), 5)


if __name__ == "__main__":
    unittest.main()
