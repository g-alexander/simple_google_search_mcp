# Simple Google MCP Server

MCP server for integration with Google Custom Search API and web content downloading. This service was specifically developed for use with **Cline** - an AI development assistant.

## Description

The server provides two main tools:

1. **web_search** - search the web using Google Custom Search API
2. **download_url** - download and clean web page content

The server operates using the MCP (Model Context Protocol) and allows Cline to perform web searches and load page content for contextual analysis.

## Features

- 🌍 Google search with site filtering capability
- 📄 Download and clean HTML content using trafilatura
- 🔧 Configurable number of search results
- 🎯 Search on specific websites
- 🚀 Asynchronous request processing

## Requirements

- Python 3.8+
- Google Custom Search API Key
- Google Search Engine ID (Search Engine ID)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/g-alexander/simple_google_search_mcp.git
cd simple_google_search_mcp
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get API keys

To work with Google Custom Search API, you need to:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable "Custom Search API"
4. Create credentials (API Key) in the "Credentials" section
5. Create a search engine on [CSE](https://programmablesearchengine.google.com/)
6. Get the search engine ID (cx)

### 4. Configure environment variables

You can configure environment variables in two ways:

#### Method 1: Through system environment variables

**Linux/Mac:**
```bash
export GOOGLE_API_KEY="your-api-key"
export GOOGLE_SEARCH_ENGINE_ID="your-cx-id"
```

**Windows (PowerShell):**
```powershell
$env:GOOGLE_API_KEY="your-api-key"
$env:GOOGLE_SEARCH_ENGINE_ID="your-cx-id"
```

**Windows (CMD):**
```cmd
set GOOGLE_API_KEY=your-api-key
set GOOGLE_SEARCH_ENGINE_ID=your-cx-id
```

#### Method 2: Through .env file (recommended)

1. Copy the `.env.example` file:
   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and fill in your values:
   ```env
   GOOGLE_API_KEY=your-api-key
   GOOGLE_SEARCH_ENGINE_ID=your-cx-id
   ```

3. The `.env` file is automatically loaded when starting the script using the `python-dotenv` library.

> **Note:** The `.env` file should not be added to version control (it's already in `.gitignore`).

## Running

### Start the server

```bash
python google_mcp_server.py
```

The server will start on `http://0.0.0.0:8000` by default.

### Start with custom parameters

```bash
python google_mcp_server.py --host 127.0.0.1 --port 3000
```

## Integration with Cline

To use this MCP server with Cline:

1. Make sure the server is running and operational
2. Add the MCP server in Cline settings:
   - Click on the Cline settings icon
   - Go to the "MCP Servers" section
   - Add a new server with URL: `http://localhost:8000`
3. After connecting, Cline will be able to:
   - Perform web searches through the search command
   - Download and analyze web page content
   - Use search results in the development context

## API Tools

### web_search

Performs Google search.

**Parameters:**
- `query` (str): Search query (required)
- `site_search` (str, optional): Limit search to a specific website
- `result_count` (int, optional): Number of results (default: 3)

**Returns:**
List of results with fields:
- `link`: Page URL
- `title`: Page title
- `snippet`: Page description

### download_url

Downloads and cleans web page content.

**Parameters:**
- `url` (str): URL to download (required)
- `max_page_length` (int, optional): Maximum content length in characters

**Returns:**
Cleaned HTML content of the page

## License

MIT License
