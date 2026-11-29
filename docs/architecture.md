# TravelSeek Architecture

This diagram reflects the components and integrations described in the project README.
Review the arrows and component names against the current source code before publishing.

```mermaid
flowchart TD
    subgraph Source["Travel information source"]
        WV["WikiVoyage travel guides"]
    end

    subgraph Pipeline["Data collection and indexing pipeline"]
        DL["download.sh\nDownload selected guides"]
        EX["extract.sh\nExtract readable text"]
        IDX["index.sh\nBuild or update search index"]
        DB[("SQLite database\nFTS5 full-text index")]
        WV --> DL --> EX --> IDX --> DB
    end

    subgraph LocalApp["Locally hosted application"]
        USER["User / browser"]
        UI["Web interface\nHTML, CSS, JavaScript"]
        HTTP["BusyBox HTTPD"]
        CGI["CGI backend scripts"]
        SEARCH["Local search\nSQLite FTS5 + BM25"]
        OLLAMA["Ollama\nLlama 3.2 1B"]
        DASH["dashboard.sh\nProcess monitoring"]

        USER --> UI
        UI --> HTTP
        HTTP --> CGI
        CGI --> SEARCH
        SEARCH <--> DB
        CGI --> OLLAMA
        DASH -. monitors .-> HTTP
        DASH -. monitors .-> OLLAMA
    end

    subgraph External["External search integration"]
        DDG["DuckDuckGo Instant Answers"]
    end

    CGI <--> DDG
```
