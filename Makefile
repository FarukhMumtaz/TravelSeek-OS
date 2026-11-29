all: run

run:
	./start.sh

pipeline:
	./download.sh && ./extract.sh && ./index.sh

dashboard:
	./dashboard.sh
