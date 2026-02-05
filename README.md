# Async Research Assistant API

A FastAPI-based service that acts as a "Research Assistant". It performs background web searches and summarizes findings using Google's Gemini (via `google-genai` SDK) with Search Grounding.

## Features

- **Asynchronous Execution**: Immediate response with a Task ID; research runs in the background.
- **Search Grounding**: Uses Gemini's ability to search the web for up-to-date information.
- **Persistence**: minimal SQLite database stores query history and results.
- **Simple API**: RESTful endpoints for submitting tasks and polling status.

## Prerequisites

- Python 3.9+
- A Google Gemini API access.
- An API Key with the **Google Search** tool enabled (part of Gemini API).

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory:
    ```bash
    cd research-assistant-api
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Environment Setup**:
    Create a `.env` file in the root directory and add your Gemini API Key:
    ```bash
    GEMINI_API_KEY=your_actual_api_key_here
    ```

## Usage

### 1. Run the Server
Start the FastAPI server (default port 8001):
```bash
python3 -m uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

### 2. API Endpoints

#### Submit a Research Task
- **URL**: `/research`
- **Method**: `POST`
- **Body**:
    ```json
    {
      "query": "Current market trends for autonomous tractors"
    }
    ```
- **Response**:
    ```json
    {
      "task_id": "fe64c2b9-a622...",
      "status": "pending"
    }
    ```

#### Get Task Result
- **URL**: `/tasks/{task_id}`
- **Method**: `GET`
- **Response** (Completed):
    ```json
    {
      "id": "fe64c2b9-a622...",
      "query": "Current market trends for autonomous tractors",
      "status": "completed",
      "result": "## Executive Summary\n\nThe autonomous tractor market is growing...",
      "created_at": "...",
      "updated_at": "..."
    }
    ```

### 3. Verification Script
You can run the included verification script to test the full flow:
```bash
python3 verify_research.py
```

## Troubleshooting

- **429 Resource Exhausted**: This means you have hit the rate limit for the Gemini API (common on the free tier). The system is working, but the model cannot process the request at that moment.
- **404 Model Not Found**: Ensure you are using a supported model name in `gemini_client.py`. Currently configured for `gemini-flash-latest`.
