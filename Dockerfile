FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    busybox \
    python3 \
    sqlite3 \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
RUN chmod +x *.sh web/cgi-bin/*.cgi

# Expose the web port
EXPOSE 8080


CMD ["busybox", "httpd", "-p", "8080", "-h", "web", "-f"]
