# TravelSeek
### A Self-Hosted Travel Search Engine for Pakistan

TravelSeek is a locally hosted, vertical search engine designed to make travel information about Pakistan easier to discover and explore.

The project uses WikiVoyage travel guides as its primary data source and combines a custom Bash/Python data-processing pipeline, SQLite full-text search, and a locally running language model.

Users can search for travel destinations, retrieve relevant information from locally indexed documents, and interact with an AI-assisted interface.

TravelSeek was developed as a practical engineering project to explore information retrieval, Linux process management, database systems, backend integration, and locally hosted AI applications.

---

## 1. Features

### Full-Text Search
- Uses SQLite FTS5 for full-text indexing and searching.
- Implements BM25 ranking to prioritize relevant search results.
- Stores extracted travel information in a local SQLite database.
- Supports searching through locally collected travel documents.

### AI-Assisted Search
- Integrates Ollama with the Llama 3.2 1B model.
- Provides conversational summaries for travel-related queries.
- Runs the language model locally instead of depending on a hosted AI API.

### Web Interface
- Built with HTML, CSS, and JavaScript.
- Responsive interface with a glassmorphism-inspired design.
- Live autocomplete for search queries.
- Displays locally retrieved travel information through a web interface.

### External Search Integration
- Integrates DuckDuckGo Instant Answers.
- Supplements locally indexed information with external instant-answer results.

### Process Monitoring
- Uses Linux process-management utilities to monitor application services.
- Includes a dashboard script for inspecting running processes.

---

## 2. System Architecture

TravelSeek is organized around three main components:

1. **Data Collection and Processing:** Bash scripts download selected WikiVoyage guides, while Python processes HTML content and extracts readable text.
2. **Search and Indexing:** Extracted documents are stored and indexed using SQLite FTS5. BM25 is used to rank search results.
3. **Application and AI Layer:** BusyBox HTTPD serves the web application through CGI. The application integrates with Ollama for locally generated AI-assisted responses.

### Architecture Diagram

The following diagram illustrates the main components and their relationships.

```mermaid
flowchart TD
    A["WikiVoyage Travel Guides"]

    subgraph Pipeline["Data Collection and Indexing"]
        B["download.sh"]
        C["extract.sh"]
        D["index.sh"]
        E[("SQLite Database<br/>FTS5 Index")]
        
        B --> C
        C --> D
        D --> E
    end

    subgraph Application["TravelSeek Application"]
        F["User / Browser"]
        G["HTML, CSS, JavaScript"]
        H["BusyBox HTTPD"]
        I["CGI Backend"]
        J["Local Search<br/>FTS5 + BM25"]
        K["Ollama<br/>Llama 3.2 1B"]
        
        F --> G
        G --> H
        H --> I
        I --> J
        J <--> E
        I --> K
    end

    L["DuckDuckGo Instant Answers"]

    I <--> L
    A --> B
```

For additional architecture details, see [`docs/architecture.md`](docs/architecture.md).

---

## 3. Operating Systems Concepts

A key objective of TravelSeek was to apply operating systems concepts in a practical application rather than only studying them theoretically.

| Concept | Implementation |
|---|---|
| Process Management | `pgrep` and `ps` are used in `dashboard.sh` to monitor running services. |
| File Locking | `flock` in `index.sh` prevents overlapping indexing operations. |
| Process Creation | CGI request handling involves executing backend scripts through the web server. |
| Environment Variables | CGI environment variables pass request information to backend scripts. |
| Shell Pipelines | Bash scripts coordinate downloading, extraction, and indexing. |
| Concurrency Control | File locking helps prevent conflicting indexing operations. |

These implementations provide practical exposure to Linux processes, shell scripting, process execution, and concurrent resource access.

---

## 4. Engineering Decisions

The project uses lightweight technologies to keep the system locally deployable and understandable.

Some of the main technical decisions include:

| Decision | Reasoning |
|---|---|
| SQLite FTS5 | Provides local full-text indexing without requiring a separate database server. |
| BM25 Ranking | Helps order search results according to relevance. |
| Bash and Python | Separates pipeline orchestration from document processing. |
| BusyBox HTTPD | Provides a lightweight web-serving and CGI environment. |
| Ollama | Allows local language-model integration. |
| `flock` | Prevents multiple indexing operations from running concurrently. |

A more detailed explanation of these choices, including trade-offs and areas for improvement, is available in:

**[Engineering Decisions](docs/engineering-decisions.md)**

---

## 5. Technology Stack

| Component | Technology |
|---|---|
| Scripting | Bash |
| Backend | Python 3 |
| Database | SQLite |
| Full-Text Search | SQLite FTS5 |
| Ranking | BM25 |
| Frontend | HTML, CSS, JavaScript |
| Local AI Runtime | Ollama |
| Language Model | Llama 3.2 1B |
| Web Server | BusyBox HTTPD |
| External Search | DuckDuckGo Instant Answers |
| Operating System | Linux |

---

## 6. Project Structure

The repository is organized into scripts, application components, documentation, and project screenshots.

```text
TravelSeekV2/
│
├── download.sh
├── extract.sh
├── index.sh
├── start.sh
├── dashboard.sh
│
├── data/
│   └── Downloaded travel documents
│
├── clean/
│   └── Extracted text documents
│
├── db/
│   └── SQLite database
│
├── logs/
│   └── Application logs
│
├── web/
│   └── Frontend and CGI application
│
├── docs/
│   ├── architecture.md
│   └── engineering-decisions.md
│
└── screenshots/
    ├── homepage/
    ├── search-results/
    ├── ai-assistant/
    └── system/
```

*Note: Adjust the directory tree to match the actual repository. The data, clean, database, and log directory names above reflect the documented project organization.*

---

## 7. Project Setup

### Prerequisites

Make sure the following tools are available on your Linux system:

- Bash
- Python 3
- SQLite with FTS5 support
- BusyBox HTTPD
- Ollama

### Install the Ollama Model

```bash
ollama pull llama3.2:1b
```

### Clone the Repository

```bash
git clone <repository-url>
cd TravelSeekV2
```

### Make Scripts Executable

```bash
chmod +x *.sh
```

### Run the Project

Execute the scripts in the following order.

**Step 1: Download Travel Guides**

```bash
./download.sh
```

Downloads the selected WikiVoyage travel guides.

**Step 2: Extract Document Content**

```bash
./extract.sh
```

Processes downloaded HTML documents and extracts readable text.

**Step 3: Build the Search Index**

```bash
./index.sh
```

Creates and populates the SQLite FTS5 database.

**Step 4: Start the Application**

```bash
./start.sh
```

Launches the application services.

**Step 5: Open TravelSeek**

Open the following address in your browser:

```text
http://localhost:8080
```

---

## 8. Application Screenshots

Screenshots are maintained in the `screenshots/` directory to document the application's interface and behavior.

### Homepage

![TravelSeek Homepage](screenshots/homepage/homepage.png)

### Search Results

![TravelSeek Search Results](screenshots/search-results/search-results.png)

### AI Assistant

![TravelSeek AI Assistant](screenshots/ai-assistant/ai-response.png)

### System Monitoring

![TravelSeek System Dashboard](screenshots/system/service-dashboard.png)

*Replace these image paths with the actual screenshot filenames you add to the repository.*

---

## 9. Engineering Goals

TravelSeek focuses on understanding and implementing the core components of a search application.

The project explores:

- Building a document collection and processing pipeline.
- Extracting useful information from HTML documents.
- Designing a local full-text search system.
- Applying relevance ranking to search results.
- Managing database access during indexing.
- Monitoring Linux application processes.
- Connecting frontend components with backend scripts through CGI.
- Integrating a locally hosted language model.

The project also provides an opportunity to study how different system components communicate and work together in a self-hosted environment.

---

## 10. Future Improvements

Potential areas for further development include:

- Expanding the collection of travel documents.
- Improving search relevance and ranking.
- Adding destination-based filtering.
- Improving error handling and structured logging.
- Introducing automated indexing updates.
- Adding search and pipeline tests.
- Improving the AI assistant's use of retrieved travel information.
- Adding service health checks and performance measurements.

---

## 11. Documentation

Additional project documentation:

- [System Architecture](docs/architecture.md)
- [Engineering Decisions](docs/engineering-decisions.md)

These documents explain the system components, their relationships, and the reasoning behind the main technical choices.

---

## Conclusion

TravelSeek is a practical exploration of building a self-hosted search system using Linux tools and lightweight technologies.

It brings together data collection, document processing, information retrieval, database management, process monitoring, web development, and local language-model integration in one project.

The focus is not simply on building a search interface, but on understanding how the underlying components work together to form a complete application.
