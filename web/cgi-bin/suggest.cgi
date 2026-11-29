#!/bin/bash
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
export DB_FILE="$(dirname $(dirname "$SCRIPT_DIR"))/db/site.db"
export QS="$QUERY_STRING"
echo "Content-Type: application/json; charset=UTF-8"; echo ""

python3 -c "
import os, sqlite3, urllib.parse, json
qs = os.environ.get('QS', '')
if qs.startswith('q='): qs = qs[2:]
q = urllib.parse.unquote_plus(qs).strip().lower()
if not q: print('[]'); exit(0)
try:
    conn = sqlite3.connect(os.environ.get('DB_FILE'))
    c = conn.cursor()
    c.execute('CREATE VIRTUAL TABLE IF NOT EXISTS pages_vocab USING fts5vocab(pages, \'row\');')
    c.execute('SELECT term FROM pages_vocab WHERE term LIKE ? ORDER BY term LIMIT 5', (q + '%',))
    print(json.dumps([r[0] for r in c.fetchall()]))
except: print('[]')
"
