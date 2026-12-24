"""Simple Web UI for the One-Agent, One-Skill, One-Tool BRD workflow."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from skill import BRD_SECTIONS
from tool import create_brd_docx

OUTPUT_FILE = Path("BRD.docx")

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Business Analyst BRD Agent</title>
  <style>
    * { box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }
    body { margin: 0; background: #f5f7fb; color: #1e293b; padding: 32px 16px; }
    .card { max-width: 720px; margin: 0 auto; background: #fff; border-radius: 12px;
            padding: 28px; box-shadow: 0 4px 20px rgba(0,0,0,0.06); }
    h1 { margin: 0 0 6px; font-size: 22px; }
    .sub { color: #64748b; font-size: 14px; margin-bottom: 20px; }
    label { display: block; font-weight: 600; margin: 14px 0 6px; font-size: 14px; }
    textarea, input[type="text"] {
      width: 100%; padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 8px;
      font-size: 14px;
    }
    textarea { min-height: 90px; resize: vertical; }
    button {
      margin-top: 16px; background: #2563eb; color: #fff; border: none;
      padding: 10px 18px; border-radius: 8px; font-size: 14px; font-weight: 600;
      cursor: pointer;
    }
    button:hover { background: #1d4ed8; }
    .badge { display: inline-block; background: #e0f2fe; color: #0369a1;
             padding: 3px 8px; border-radius: 999px; font-size: 12px; margin-right: 6px; }
    .hidden { display: none; }
    .result { margin-top: 18px; padding: 14px; border-radius: 8px; background: #ecfdf5;
              border: 1px solid #a7f3d0; color: #065f46; font-size: 14px; }
    .download { display: inline-block; margin-top: 10px; background: #059669; color: #fff;
                text-decoration: none; padding: 8px 14px; border-radius: 6px; font-weight: 600; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Business Analyst BRD Agent</h1>
    <div class="sub">
      <span class="badge">1 Agent: Business Analyst</span>
      <span class="badge">1 Skill: BRD Template</span>
      <span class="badge">1 Tool: Word (.docx)</span>
    </div>

    <label for="req">Step 1: Enter your business problem or project requirements</label>
    <textarea id="req" placeholder="Example: Build an employee leave management portal..."></textarea>
    <button onclick="analyze()">Analyze Requirements</button>

    <div id="followup-box" class="hidden">
      <h3 style="margin-top:22px; font-size:16px;">Step 2: Follow-up Questions (for missing info)</h3>
      <div id="questions"></div>
      <button onclick="generate()">Generate &amp; Validate BRD (.docx)</button>
    </div>

    <div id="result" class="result hidden"></div>
  </div>

  <script>
    let missingSections = [];
    let initialText = "";

    async function analyze() {
      initialText = document.getElementById("req").value.trim();
      if (!initialText) { alert("Please enter project requirements first."); return; }

      const res = await fetch("/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_input: initialText })
      });
      const data = await res.json();
      missingSections = data.missing;

      const qDiv = document.getElementById("questions");
      qDiv.innerHTML = "";
      missingSections.forEach((item, idx) => {
        qDiv.innerHTML += `
          <label for="q_${idx}">${item.section}: <span style="font-weight:400;color:#475569">${item.question}</span></label>
          <input type="text" id="q_${idx}" placeholder="Enter details (or leave blank for TBD)" />
        `;
      });

      document.getElementById("followup-box").classList.remove("hidden");
      document.getElementById("result").classList.add("hidden");
    }

    async function generate() {
      const answers = {};
      missingSections.forEach((item, idx) => {
        answers[item.section] = document.getElementById(`q_${idx}`).value.trim() || "TBD";
      });

      const res = await fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_input: initialText, answers })
      });
      const data = await res.json();

      const box = document.getElementById("result");
      box.innerHTML = `<strong>${data.message}</strong><br><a class="download" href="/download">Download BRD.docx</a>`;
      box.classList.remove("hidden");
    }
  </script>
</body>
</html>
"""


class BRDHandler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/download" and OUTPUT_FILE.exists():
            data = OUTPUT_FILE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
            self.send_header("Content-Disposition", 'attachment; filename="BRD.docx"')
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))
        user_input = data.get("user_input", "")

        if self.path == "/analyze":
            missing = [
                {"section": sec, "question": q}
                for sec, q in BRD_SECTIONS.items()
                if sec.lower() not in user_input.lower()
            ]
            self._send_json({"missing": missing})
        elif self.path == "/generate":
            answers = data.get("answers", {})
            brd_data = {
                sec: answers.get(sec, user_input)
                for sec in BRD_SECTIONS
            }
            message = create_brd_docx(
                project_title=user_input[:50] or "Project",
                brd_data=brd_data,
                filename=str(OUTPUT_FILE),
            )
            self._send_json({"message": message})
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        return  # Keep console clean


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), BRDHandler)
    print("UI running at http://127.0.0.1:8000 (Press Ctrl+C to stop)")
    server.serve_forever()
