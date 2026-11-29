#!/bin/bash
echo "Downloading 10 pristine travel guides..."
mkdir -p raw
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

curl -s -A "$UA" -o raw/pakistan.html https://en.wikivoyage.org/wiki/Pakistan
curl -s -A "$UA" -o raw/lahore.html https://en.wikivoyage.org/wiki/Lahore
curl -s -A "$UA" -o raw/karachi.html https://en.wikivoyage.org/wiki/Karachi
curl -s -A "$UA" -o raw/islamabad.html https://en.wikivoyage.org/wiki/Islamabad
curl -s -A "$UA" -o raw/hunza.html https://en.wikivoyage.org/wiki/Hunza_Valley
curl -s -A "$UA" -o raw/murree.html https://en.wikivoyage.org/wiki/Murree
curl -s -A "$UA" -o raw/peshawar.html https://en.wikivoyage.org/wiki/Peshawar
curl -s -A "$UA" -o raw/quetta.html https://en.wikivoyage.org/wiki/Quetta
curl -s -A "$UA" -o raw/multan.html https://en.wikivoyage.org/wiki/Multan
curl -s -A "$UA" -o raw/skardu.html https://en.wikivoyage.org/wiki/Skardu

echo "Download complete. Files in raw/: $(ls raw/ | wc -l)"
