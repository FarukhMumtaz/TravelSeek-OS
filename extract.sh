#!/bin/bash
echo "Extracting text from HTML..."
rm -rf clean/*
mkdir -p clean

python3 -c "
import os, re
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.t=[]; self.ig=False
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript'): self.ig=True
        elif tag in ('p','br','h1','h2','h3','li','div'): self.t.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style','noscript'): self.ig=False
    def handle_data(self, data):
        if not self.ig: self.t.append(data)

for f in os.listdir('raw'):
    if f.endswith('.html'):
        with open(f'raw/{f}', 'r', encoding='utf-8', errors='ignore') as file: html=file.read()
        p=P(); p.feed(html)
        text=re.sub(r'\n\s*\n', '\n', ''.join(p.t))
        with open(f'clean/{f}.txt', 'w', encoding='utf-8') as out: out.write(text.strip())
"
echo "Extraction done."
