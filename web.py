import json
from http.server import BaseHTTPRequestHandler, HTTPServer  # built-in web server
from pathlib import Path
from agent import answer


class Handler(BaseHTTPRequestHandler):       # decides what to do per request
    def send(self, body, kind, status=200):  # helper to send a response
        self.send_response(status)           # 200 means OK
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)               # send the content

    def do_GET(self):                        # browser opens the page
        self.send(Path("index.html").read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):                       # page sends a question
        try:
            size = int(self.headers["Content-Length"])     # how much was sent
            data = json.loads(self.rfile.read(size))       # read it
            history = data["history"]                      # chat memory
            reply, sources = answer(data["question"], history)
            result = {"reply": reply, "history": history}
            status = 200
        except (Exception, SystemExit) as error:           # show problems
            result, status = {"reply": f"Error: {error}"}, 500
        self.send(json.dumps(result).encode(), "application/json", status)


if __name__ == "__main__":
    print("Open http://localhost:8000  (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()  # this PC only
