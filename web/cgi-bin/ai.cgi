#!/bin/bash
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
export DB_FILE="$(dirname $(dirname "$SCRIPT_DIR"))/db/site.db"
export QUERY_STRING="$QUERY_STRING"

echo "Content-Type: text/plain; charset=UTF-8"; echo ""

python3 << 'PY_END'
import os, sqlite3, re, json, urllib.request, urllib.parse
qs = os.environ.get('QUERY_STRING', '')
params = urllib.parse.parse_qs(qs)
query = params.get('q', [''])[0].strip()
context = params.get('context', [''])[0].strip()
safe_q = re.sub(r'[\+\-\*\"\(\):%\?\!]', ' ', query).strip()
if not safe_q: exit(0)
conn = sqlite3.connect(os.environ.get('DB_FILE'))
cursor = conn.cursor()
try:
    if context:
        prompt = f"You are an expert travel guide for Pakistan. Context:\n{context}\n\nUser question: {query}\n\nAnswer directly in 1-2 sentences."
    else:
        cursor.execute('SELECT title, body FROM pages WHERE pages MATCH ? ORDER BY rank LIMIT 2', (safe_q,))
        res = cursor.fetchall()
        if not res: print("No local travel guides found."); exit(0)
        ctx = '\n'.join([f'{r[0]}: {r[1][:300]}' for r in res])
        prompt = f'You are an expert travel assistant. Based on these guides, answer in 2 sentences: "{query}".\n\n{ctx}'
    data = json.dumps({'model': 'llama3.2:1b', 'prompt': prompt, 'stream': False, 'keep_alive': '1h', 'options': {'num_predict': 150, 'temperature': 0.2}}).encode('utf-8')
    req = urllib.request.Request('http://localhost:11434/api/generate', data=data, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as resp:
        print(json.loads(resp.read().decode('utf-8')).get('response', '').strip())
except Exception as e: print(f"AI offline: {e}")
PY_END
