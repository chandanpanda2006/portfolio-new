"""
server.py — Flask backend for Chandan Panda's Portfolio
Serves static portfolio files and proxies Groq API calls securely.
"""

import os
import requests
from flask import Flask, send_from_directory, request, jsonify
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Absolute path to the portfolio static files
PORTFOLIO_DIR = os.path.join(os.path.dirname(__file__), 'portfolio')

app = Flask(__name__, static_folder=PORTFOLIO_DIR, static_url_path='')

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_URL = 'https://api.groq.com/openai/v1/chat/completions'


# ── Serve the portfolio ──────────────────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory(PORTFOLIO_DIR, 'index.html')


@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory(PORTFOLIO_DIR, filename)


# ── Groq API Proxy (keeps API key server-side) ────────────────────────────────
@app.route('/api/chat', methods=['POST'])
def chat():
    if not GROQ_API_KEY:
        return jsonify({'error': {'message': 'GROQ_API_KEY not configured on server.'}}), 500

    payload = request.get_json()
    if not payload:
        return jsonify({'error': {'message': 'Invalid request body.'}}), 400

    try:
        resp = requests.post(
            GROQ_URL,
            headers={
                'Authorization': f'Bearer {GROQ_API_KEY}',
                'Content-Type': 'application/json'
            },
            json=payload,
            timeout=30
        )
        return jsonify(resp.json()), resp.status_code
    except requests.exceptions.Timeout:
        return jsonify({'error': {'message': 'Request to Groq API timed out.'}}), 504
    except Exception as e:
        return jsonify({'error': {'message': str(e)}}), 500


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
