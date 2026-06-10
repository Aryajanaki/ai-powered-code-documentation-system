"""
server.py — Flask backend.

Routes:
  GET  /         → serves frontend/index.html
  GET  /<path>   → serves static frontend assets
  POST /analyze  → runs full pipeline, returns JSON docs
"""

import json, os, sys, tempfile

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from analysis.analyzer        import analyze_path, safe_rmtree
from generation.doc_generator import generate_docs

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

RECORDS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "semantic_records.json")


# ── Static routes ──────────────────────────────────────────────────────────────

@app.route("/")
def serve_index():
    return send_from_directory("../frontend", "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory("../frontend", path)


# ── Analysis route ─────────────────────────────────────────────────────────────

@app.route("/analyze", methods=["POST"])
def analyze():
    temp_dir = None
    try:
        if "files[]" in request.files:
            files = request.files.getlist("files[]")
            if not files or all(f.filename == "" for f in files):
                return jsonify({"error": "No files provided"}), 400

            temp_dir = tempfile.mkdtemp()
            for file in files:
                if not file.filename: continue
                dest = os.path.join(temp_dir, file.filename.replace("\\", "/"))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                file.save(dest)
                print(f"[Server] Saved: {file.filename}")

            saved = [os.path.join(r, f) for r, _, fs in os.walk(temp_dir) for f in fs]
            input_path = saved[0] if len(saved) == 1 else temp_dir
            print(f"[Server] {'Single file' if len(saved) == 1 else f'{len(saved)} files'}: {input_path}")

        elif "repo_url" in request.form:
            input_path = request.form["repo_url"].strip()
            if not input_path:
                return jsonify({"error": "No URL provided"}), 400
            print(f"[Server] Git URL: {input_path}")

        else:
            return jsonify({"error": "No input provided"}), 400

        records = analyze_path(input_path)

        with open(RECORDS_PATH, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)
        print(f"[Server] Saved {len(records)} records → semantic_records.json")

        docs = generate_docs(RECORDS_PATH)

        combined = "\n\n".join(
            f"---\n<!-- FILE: {fname} -->\n\n{content}"
            for fname, content in docs.items()
        ).strip()

        return jsonify({
            "success": True,
            "documentation": combined,
            "documents": docs,
            "stats": {
                "files_analyzed": len([r for r in records if r.get("type") == "function"]),
                "errors":         len([r for r in records if r.get("type") == "error"]),
            },
        })

    except Exception as e:
        import traceback; traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500

    finally:
        safe_rmtree(temp_dir)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
