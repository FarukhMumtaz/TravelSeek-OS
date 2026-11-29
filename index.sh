#!/bin/bash
LOCK_FILE="/tmp/travelseek.lock"
exec 200>"$LOCK_FILE"
flock -n 200 || { echo "Error: Indexer already running!"; exit 1; }

rm -f db/site.db
echo "Building SQLite FTS5 index..."

python3 -c "
import os, sqlite3
conn = sqlite3.connect('db/site.db')
c = conn.cursor()
c.execute('CREATE VIRTUAL TABLE pages USING fts5(url, title, body, tokenize=\"porter\");')

count = 0
for f in os.listdir('clean'):
    if f.endswith('.txt'):
        with open(f'clean/{f}', 'r', encoding='utf-8') as file: lines = file.readlines()
        if not lines: continue
        title = lines[0].strip()
        body = ' '.join(lines[1:])
        url = 'https://en.wikivoyage.org/wiki/' + f.replace('.html.txt', '')
        c.execute('INSERT INTO pages (url, title, body) VALUES (?, ?, ?)', (url, title, body))
        count += 1
conn.commit(); conn.close()
print(f'Indexed {count} pages.')
"
