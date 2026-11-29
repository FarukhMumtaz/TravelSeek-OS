#!/bin/bash
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
export DB_FILE="$(dirname $(dirname "$SCRIPT_DIR"))/db/site.db"
export RAW_QUERY_STRING="$QUERY_STRING"

echo "Content-Type: text/html; charset=UTF-8"
echo ""
cat << 'HTML_HEAD'
<html><head><meta charset="UTF-8"><title>TravelSeek Results</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/themes/prism-tomorrow.min.css">
<style>
:root { --bg: #0f172a; --text: #e2e8f0; --glass: rgba(30, 41, 59, 0.7); --border: rgba(255, 255, 255, 0.1); --accent: #3b82f6; }
body { font-family: 'Segoe UI', system-ui, sans-serif; background: var(--bg); color: var(--text); margin: 0; padding: 40px 20px; background-image: radial-gradient(circle at top right, #1e1b4b, #0f172a); min-height: 100vh; }
.container { max-width: 850px; margin: 0 auto; }
h1 { font-size: 2rem; background: -webkit-linear-gradient(45deg, #60a5fa, #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 20px; display: inline-block; }
form { display: flex; gap: 10px; margin-bottom: 30px; }
input[type="text"] { flex: 1; padding: 15px 25px; border-radius: 50px; border: 1px solid var(--border); background: var(--glass); color: white; font-size: 1rem; outline: none; backdrop-filter: blur(10px); }
input[type="submit"] { padding: 15px 30px; border-radius: 50px; border: none; background: var(--accent); color: white; font-weight: bold; cursor: pointer; }
h2 { font-size: 1.3rem; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-top: 40px; color: #94a3b8; }
.result { margin-bottom: 25px; }
.title { font-size: 1.2rem; color: #60a5fa; text-decoration: none; font-weight: 600; }
.title:hover { text-decoration: underline; }
.url { color: #10b981; font-size: 0.85rem; margin: 4px 0; }
.snippet { color: #cbd5e1; font-size: 0.95rem; line-height: 1.6; }
.highlight { color: #fbbf24; font-weight: bold; background: rgba(251, 191, 36, 0.1); padding: 0 3px; border-radius: 3px; }
.ai-box { background: var(--glass); border: 1px solid var(--border); border-left: 4px solid var(--accent); padding: 25px; border-radius: 12px; margin-bottom: 30px; backdrop-filter: blur(10px); box-shadow: 0 8px 32px rgba(0,0,0,0.2); }
.ai-title { font-size: 1.2rem; color: #a78bfa; font-weight: bold; margin-bottom: 15px; display: flex; align-items: center; gap: 8px; }
.ai-text { color: #e2e8f0; line-height: 1.7; white-space: pre-wrap; }
.chat-container { display: none; margin-top: 20px; border-top: 1px solid var(--border); padding-top: 15px; }
.chat-history { max-height: 300px; overflow-y: auto; margin-bottom: 15px; font-size: 0.95rem; }
.chat-user { color: #60a5fa; font-weight: bold; margin-top: 15px; }
.chat-ai { color: #e2e8f0; margin-top: 5px; background: rgba(0,0,0,0.2); padding: 12px; border-radius: 8px; }
.chat-input-wrapper { display: flex; gap: 10px; }
.chat-input { flex: 1; padding: 12px 20px; border-radius: 50px; border: 1px solid var(--border); background: rgba(0,0,0,0.2); color: white; outline: none; }
.chat-btn { padding: 12px 25px; border-radius: 50px; background: var(--accent); border: none; color: white; cursor: pointer; font-weight: bold; }
.spinner { animation: pulse 1.5s infinite; }
@keyframes pulse { 0% { opacity: 0.5; } 50% { opacity: 1; } 100% { opacity: 0.5; } }
pre[class*="language-"] { border-radius: 8px; margin-top: 10px; }
</style></head><body>
<div class="container">
<h1><a href="/" style="text-decoration:none; color:inherit;">TravelSeek</a></h1>
HTML_HEAD

RAW_QUERY=$(echo "$QUERY_STRING" | sed -n 's/^q=//p')
QUERY=$(python3 -c "import urllib.parse; print(urllib.parse.unquote_plus('''$RAW_QUERY'''))")
SAFE_QUERY=$(python3 -c "import html; print(html.escape('''$QUERY'''))")

echo "<form action='/cgi-bin/search.cgi' method='GET'>"
echo "<input type='text' name='q' value='$SAFE_QUERY' placeholder='Search travel guides...' required>"
echo "<input type='submit' value='Search'>"
echo "</form>"

if [ -z "$QUERY" ]; then echo "</div></body></html>"; exit 0; fi

echo "<h2>✨ AI Assistant</h2>"
echo "<div class='ai-box'>"
echo "<div class='ai-title'><span>TravelSeek Copilot</span></div>"
echo "<div class='ai-text spinner' id='ai-summary'>🧠 Reading travel guides...</div>"
echo "<div class='chat-container' id='chat-container'>"
echo "<div class='chat-history' id='chat-history'></div>"
echo "<div class='chat-input-wrapper'>"
echo "<input type='text' class='chat-input' id='chat-input' placeholder='Ask a follow-up question...' onkeypress='if(event.key===\"Enter\") askAI()'>"
echo "<button class='chat-btn' onclick='askAI()'>Ask</button>"
echo "</div></div></div>"

echo "<h2>Local Travel Guides</h2>"
python3 -c "
import sqlite3, os, html, re
conn = sqlite3.connect(os.environ.get('DB_FILE'))
cursor = conn.cursor()
safe_query = re.sub(r'[\+\-\*\"\(\):%\?\!]', ' ', '''$QUERY''').strip()
try:
    cursor.execute('SELECT title, url, snippet(pages, 2, \"<span class=\x27highlight\x27>\", \"</span>\", \"...\", 15) FROM pages WHERE pages MATCH ? ORDER BY rank LIMIT 5', (safe_query,))
    for r in cursor.fetchall():
        print(f'<div class=\"result\"><a href=\"{html.escape(r[1])}\" target=\"_blank\" class=\"title\">{html.escape(r[0])}</a><div class=\"url\">{html.escape(r[1])}</div><div class=\"snippet\">{r[2]}</div></div>')
except: print('<p>No local results found.</p>')
"

cat << 'HTML_JS'
<script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/prism.min.js"></script>
<script>
document.addEventListener("DOMContentLoaded", function() {
    const query = new URLSearchParams(window.location.search).get('q');
    const aiBox = document.getElementById('ai-summary');
    const chatCont = document.getElementById('chat-container');
    if (!query) return;
    fetch('/cgi-bin/ai.cgi?q=' + encodeURIComponent(query))
        .then(r => r.text()).then(text => {
            aiBox.classList.remove('spinner'); aiBox.innerHTML = "";
            let i = 0; function type() {
                if (i < text.length) {
                    aiBox.innerHTML += text.charAt(i); i++;
                    setTimeout(type, 5);
                } else { chatCont.style.display = 'block'; }
            } type();
        }).catch(() => { aiBox.classList.remove('spinner'); aiBox.innerHTML = "AI is offline."; });
});
function askAI() {
    const input = document.getElementById('chat-input');
    const question = input.value.trim(); if (!question) return;
    const history = document.getElementById('chat-history');
    const ctx = document.getElementById('ai-summary').innerText;
    history.innerHTML += `<div class="chat-user">You: ${question}</div>`; input.value = '';
    const lid = 'l-' + Date.now();
    history.innerHTML += `<div id="${lid}" class="chat-ai spinner">Thinking...</div>`;
    history.scrollTop = history.scrollHeight;
    fetch('/cgi-bin/ai.cgi?q=' + encodeURIComponent(question) + '&context=' + encodeURIComponent(ctx))
        .then(r => r.text()).then(text => {
            document.getElementById(lid).remove();
            let div = document.createElement('div'); div.className = 'chat-ai';
            div.innerHTML = `<strong>Copilot:</strong><br>${text}`;
            history.appendChild(div); history.scrollTop = history.scrollHeight;
        });
}
</script>
</div></body></html>
HTML_JS
