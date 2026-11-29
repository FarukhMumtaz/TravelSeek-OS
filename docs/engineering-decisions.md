# TravelSeek — Engineering Decisions

This document records the technical choices described in the current project README. It is intended to explain the reasoning behind the design, not to claim that every alternative was benchmarked.

## 1. Project scope

TravelSeek is a self-hosted, vertical search engine for travel information about Pakistan. The documented data source is WikiVoyage travel guides. The application combines a local document pipeline, full-text search, a browser interface, and a locally hosted language model.

## 2. Decision: use a Bash/Python processing pipeline

**Choice:** Use Bash scripts to coordinate downloading, extraction, and indexing, with Python used for document processing.

**Reasoning:** The pipeline is divided into explicit stages. This makes each stage easier to run and inspect independently and demonstrates practical shell scripting and process orchestration.

**Trade-off:** A script-based pipeline is lightweight, but failures and partial runs need clear exit codes, logs, and validation between stages.

**Verify in the implementation:** Confirm which tasks are performed by Bash and which are performed by Python, and document the actual input/output directories.

## 3. Decision: use SQLite FTS5 for local search

**Choice:** Store the searchable documents in SQLite and use its FTS5 full-text search extension.

**Reasoning:** SQLite provides a compact, local database without requiring a separate database server. FTS5 provides full-text indexing within the same database.

**Trade-off:** This keeps deployment simple, but the design may need reconsideration if the dataset, concurrent workload, or operational requirements grow substantially.

**Verify in the implementation:** Record the actual table schema, tokenizer configuration, indexed fields, and database location.

## 4. Decision: use BM25 ranking

**Choice:** Use BM25 ranking for ordering full-text search results.

**Reasoning:** Search results should be ordered by estimated relevance rather than simply by document insertion order.

**Trade-off:** Ranking quality depends on document quality, indexed fields, query handling, and tuning. The README does not provide benchmark results, so no claim is made that BM25 has been compared against other ranking methods.

**Verify in the implementation:** Document the exact FTS5 query and ranking expression used by the search code.

## 5. Decision: use BusyBox HTTPD with CGI

**Choice:** Serve the web interface using BusyBox HTTPD and use CGI to connect web requests to backend scripts.

**Reasoning:** This is a lightweight way to serve a small self-hosted application and provides a practical opportunity to work with CGI request handling and process execution.

**Trade-off:** CGI is simple, but it is not automatically the best fit for high request volumes or long-running application workloads. Request handling, input validation, and error reporting must be implemented carefully.

**Verify in the implementation:** Record the actual CGI script paths, request methods, environment variables used, and how responses are returned.

## 6. Decision: run the language model locally with Ollama

**Choice:** Integrate Ollama with the Llama 3.2 1B model for AI-assisted responses.

**Reasoning:** A local model supports a self-hosted workflow and avoids making a hosted AI API a required part of the documented design.

**Trade-off:** Local inference depends on available system resources. Response speed and output quality should be measured on the machine used to run the project.

**Verify in the implementation:** Document how the application calls Ollama, what context is supplied to the model, and how unavailable-model or service errors are handled.

## 7. Decision: keep external instant answers as a supplement

**Choice:** Integrate DuckDuckGo Instant Answers alongside the local search experience.

**Reasoning:** The integration can supplement locally indexed travel documents with external instant-answer results.

**Trade-off:** External results depend on network access and the external service. The application should continue to explain or handle cases where that service is unavailable.

**Verify in the implementation:** Document which queries are sent externally, how results are displayed, and what happens when the request fails.

## 8. Decision: monitor application processes with Linux tools

**Choice:** Use `pgrep` and `ps` in `dashboard.sh` to inspect the state of the AI and web-server processes.

**Reasoning:** These standard Linux utilities provide a lightweight way to inspect whether expected processes are running.

**Trade-off:** Process presence alone does not prove that a service is healthy or responding correctly. A future improvement could add an application-level health check.

**Verify in the implementation:** Record the exact process matching logic and avoid relying on overly broad process-name matches.

## 9. Concurrency: protect indexing with file locking

**Choice:** Use `flock` in `index.sh` to prevent multiple indexing runs from modifying the database at the same time.

**Reasoning:** Serializing indexing operations reduces the risk of conflicting writers during the indexing workflow.

**Trade-off:** Locking prevents overlapping runs, but it does not replace database transactions, error handling, or backup procedures.

**Verify in the implementation:** Document the lock-file location, lock mode, behavior when a lock is already held, and cleanup behavior after failure.

## 10. Current limitations and future engineering work

The README describes the architecture and main technologies, but it does not provide measured performance or reliability results. Useful next steps include:

- Add structured logs and clear error messages to each pipeline stage.
- Validate downloaded documents before indexing them.
- Make indexing safe to rerun and document how stale records are handled.
- Add tests for extraction, search queries, ranking, and CGI request handling.
- Add a health check that verifies service responsiveness, not just process existence.
- Measure search latency and local model response time on the target machine.
- Document database backup and recovery steps.
- Record known limitations of external instant-answer results.


