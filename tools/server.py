import json
import http.server
import socketserver
import urllib.request
import os
import zipfile
import io
from pathlib import Path

# --- CONFIGURATION ---
PORT = 8000
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "tinyllama"  # extremely lightweight for low-memory systems
WEB_DIR = Path(__file__).parent.parent / "web"
TMP_DIR = Path(__file__).parent / ".tmp"

if not TMP_DIR.exists():
    os.makedirs(TMP_DIR)

class ConverterHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def do_POST(self):
        if self.path == '/convert':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)

            file_name = data.get('name', 'test.java')
            java_code = data.get('content', '')

            # Call Ollama
            converted_code = self.call_ollama(java_code)

            # Prepare response
            response = {
                "name": file_name,
                "converted": converted_code
            }

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            self.send_error(404)

    def call_ollama(self, code):
        prompt = f"""
        [INST] 
        Convert the following Selenium Java TestNG code to Playwright TypeScript. 
        Follow these rules:
        1. Use Page Object Model if original uses it.
        2. Convert TestNG annotations to Playwright equivalents (@Test -> test, @BeforeMethod -> test.beforeEach).
        3. Ensure high readability and clean code.
        4. Return ONLY the code inside a code block.
        
        CODE:
        {code}
        [/INST]
        """
        
        payload = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }

        try:
            req = urllib.request.Request(OLLAMA_URL, data=json.dumps(payload).encode('utf-8'), method='POST')
            req.add_header('Content-Type', 'application/json')
            
            with urllib.request.urlopen(req) as response:
                res_data = json.loads(response.read().decode('utf-8'))
                return res_data.get('response', '// Conversion error from LLM')
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            print(f"Ollama HTTP Error {e.code}: {error_body}")
            return f"// Ollama Error {e.code}: {error_body}"
        except Exception as e:
            print(f"Ollama Connection Error: {str(e)}")
            return f"// Error connecting to Ollama: {str(e)}"

# Start the server
with socketserver.TCPServer(("", PORT), ConverterHandler) as httpd:
    print(f"B.L.A.S.T. Server running at http://localhost:{PORT}")
    print(f"Serving UI from {WEB_DIR}")
    httpd.serve_forever()
