# FastAPI LLM Chatbot with Conversation History and Calculator Tool

A lightweight AI chatbot backend built using **Python, FastAPI, and Ollama**. The application integrates a locally hosted Large Language Model (LLM), maintains conversation history using session IDs, and supports tool calling through a Python-based calculator.

The project demonstrates how to build an LLM-powered API that can maintain contextual conversations and execute external Python functions when required.

---

## Project Overview

Traditional chatbots respond to individual messages without necessarily remembering previous interactions. This project addresses that limitation by maintaining conversation history for each session.

It also introduces **LLM Tool Calling**, allowing the language model to request the execution of an external function rather than attempting to perform every task itself.

For example:

- A user asks a general question: the LLM generates an answer.
- A user asks a mathematical question: the LLM can invoke the calculator tool.
- A user refers to an earlier message: the application provides the previous conversation history to the LLM.

The project uses Ollama to run the language model locally, avoiding the need for a paid external LLM API.

## Key Features

- **FastAPI Backend:** Provides a REST API through a `/chat` endpoint.
- **Local LLM Integration:** Uses Ollama to run the Qwen 2.5 3B model locally.
- **Conversation History:** Maintains previous messages using session IDs.
- **Multiple Sessions:** Keeps conversations separate for different session IDs.
- **Calculator Tool:** Implements a Python calculator that supports basic arithmetic operations.
- **LLM Tool Calling:** Allows the model to decide when to invoke the calculator.
- **Interactive API Documentation:** Uses FastAPI's automatically generated Swagger UI.
- **Cross-Platform Compatibility:** Supports Windows, macOS, and Linux.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API framework |
| Uvicorn | ASGI server for running the application |
| Ollama | Local LLM runtime |
| Qwen 2.5 3B | Language model |
| Pydantic | API request validation |
| Python AST | Safely parsing mathematical expressions |
| Git and GitHub | Version control and project hosting |

---

## Project Architecture

The application follows a simple request-response architecture.

```text
                  USER / API CLIENT
                   (Swagger / Postman)
                          |
                          |
                    POST /chat
                          |
                          v
                  FASTAPI BACKEND
                          |
                 Receive user message
                          |
                          v
                  SESSION MANAGEMENT
                          |
                Retrieve conversation
                      history
                          |
                          v
                     OLLAMA LLM
                          |
                Understand the message
                          |
                 +--------+--------+
                 |                 |
             Normal Query     Math Query
                 |                 |
                 |           Calculator Tool
                 |                 |
                 |           Execute Python
                 |                 |
                 |           Return result
                 |                 |
                 +--------+--------+
                          |
                          v
                  FINAL LLM RESPONSE
                          |
                          v
                   JSON RESPONSE
                          |
                          v
                         USER
```

### How the Application Works

1. The user sends a message along with a session ID.
2. FastAPI receives and validates the request.
3. The application retrieves the conversation history associated with that session.
4. The new user message is added to the history.
5. The conversation is passed to the Ollama-hosted language model.
6. The LLM either generates a normal response or requests the calculator tool.
7. If a tool call is requested, the Python calculator executes the mathematical expression.
8. The calculator result is sent back to the LLM.
9. The LLM generates the final response.
10. The assistant's response is saved in the conversation history and returned to the user.

---

## Project Structure

```text
Fastapi-ChatBot/
│
├── main.py
│   └── FastAPI application, chat endpoint,
│       conversation history and LLM integration
│
├── calculator.py
│   └── Calculator tool implementation
│
├── requirements.txt
│   └── Python dependencies
│
├── README.md
│   └── Project documentation
│
└── venv/
    └── Virtual environment (not committed to GitHub)
```

---

# Installation and Setup

## 1. Prerequisites

Before running the project, make sure you have the following installed:

- Python 3.10 or later
- pip (Python package manager)
- Ollama
- Git (optional, for cloning the repository)
- A computer with sufficient RAM and storage to run the selected local model

The project is designed for Windows, macOS, and Linux.

### Install Python

Download Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

On some macOS and Linux installations, use:

```bash
python3 --version
```

### Install Ollama

Ollama is used to download and run the language model locally.

Official download page:

https://ollama.com/download

Choose the installer for your operating system.

After installation, verify Ollama:

```bash
ollama --version
```

### Download the Language Model

This project uses Qwen 2.5 3B.

Run:

```bash
ollama pull qwen2.5:3b
```

This downloads the model to your local machine.

To test the model:

```bash
ollama run qwen2.5:3b
```

You can enter a message to verify that the model responds correctly.

Exit the interactive model session when finished.

**Note:** The model must be available locally before starting the chatbot. The first download requires an internet connection. Subsequent inference can run locally without an external LLM API.

---

## 2. Clone the Repository

Project is hosted on GitHub:

```bash
git clone <https://github.com/IqramZargar/Fastapi-ChatBot>
```

Navigate into the project:

```bash
cd Fastapi-ChatBot
```

Alternatively, download the repository as a ZIP file and extract it.

---

## 3. Create a Virtual Environment

A virtual environment keeps project dependencies separate from other Python projects.

### Windows

Open Command Prompt or PowerShell:

```bash
python -m venv venv
```

Activate it:

**Command Prompt:**

```bash
venv\Scripts\activate.bat
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can temporarily allow scripts in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### macOS and Linux

Create the environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

---

## 4. Install Python Dependencies

The project dependencies are listed in `requirements.txt`.

```bash
pip install -r requirements.txt
```

The file contains:

```text
fastapi
uvicorn[standard]
ollama
```

To verify the installed packages:

```bash
pip list
```

---

## 5. Run the Application

Before starting the backend, ensure Ollama is installed, the model has been downloaded, and the Ollama service is running.

Start FastAPI using Uvicorn:

```bash
uvicorn main:app --reload
```

If everything is configured correctly, the application will be available at:

```text
http://127.0.0.1:8000
```

The root endpoint can be tested at:

```text
http://127.0.0.1:8000/
```

Expected response:

```json
{
  "message": "AI Chatbot API is running!"
}
```

---

# API Documentation and Testing

FastAPI automatically generates interactive API documentation using Swagger UI.

Open:

http://127.0.0.1:8000/docs

Locate the `POST /chat` endpoint.

Select **Try it out**, enter the request JSON, and click **Execute**.

## API Endpoint

### POST `/chat`

Accepts a user message and session ID, retrieves the corresponding conversation history, and returns an LLM-generated response.

### Request Body

```json
{
  "session_id": "user123",
  "message": "Hello, how are you?"
}
```

### Example Response

```json
{
  "session_id": "user123",
  "response": "Hello! I'm doing well. How can I help you today?"
}
```

---

## Testing the Application

### Test 1: Normal Conversation

Request:

```json
{
  "session_id": "session1",
  "message": "Hello, how are you?"
}
```

The LLM should generate a normal conversational response.

### Test 2: Calculator Tool

Request:

```json
{
  "session_id": "session1",
  "message": "Calculate 250 multiplied by 40."
}
```

Expected response:

```json
{
  "session_id": "session1",
  "response": "250 multiplied by 40 is 10000."
}
```

The LLM should identify the mathematical operation, invoke the calculator, receive the result, and generate a readable answer.

### Test 3: Conversation History

First request:

```json
{
  "session_id": "session1",
  "message": "My favourite programming language is Python."
}
```

Second request:

```json
{
  "session_id": "session1",
  "message": "What is my favourite programming language?"
}
```

The chatbot should remember the earlier message because both requests use the same session ID.

### Test 4: Independent Sessions

Request:

```json
{
  "session_id": "session2",
  "message": "What is my favourite programming language?"
}
```

The chatbot should not have access to the conversation stored under `session1`.

Each session maintains its own independent conversation history.

---

# Calculator Tool

The calculator is implemented in `calculator.py`.

It uses Python's Abstract Syntax Tree (AST) module to parse and evaluate mathematical expressions without using unrestricted `eval()`.

### Supported Operations

| Operation | Symbol | Example |
|---|---|---|
| Addition | + | 10 + 5 |
| Subtraction | - | 10 - 5 |
| Multiplication | * | 10 * 5 |
| Division | / | 10 / 5 |
| Exponentiation | ** | 2 ** 3 |
| Modulus | % | 10 % 3 |

The calculator validates mathematical expression nodes and rejects unsupported operations.

---

# Conversation History

Conversation history is maintained using a Python dictionary:

```python
conversation_history = {}
```

Each session ID acts as a unique key.

Example:

```python
conversation_history = {
    "session1": [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi!"},
        {"role": "user", "content": "How are you?"}
    ],

    "session2": [
        {"role": "user", "content": "What is Python?"}
    ]
}
```

The application retrieves the relevant messages and sends them to the LLM for contextual responses.

**Important:** The current implementation uses in-memory storage. Conversation history is lost when the application restarts. A database such as SQLite or PostgreSQL can be introduced for persistent storage.

---

# Troubleshooting

| Problem | Possible Solution |
|---|---|
| `python` command not found | Install Python and configure PATH, or use `python3` |
| `uvicorn` command not found | Activate the virtual environment and install requirements |
| Ollama connection refused | Start or restart the Ollama service |
| Model not found | Run `ollama pull qwen2.5:3b` |
| Slow responses | Check available RAM and CPU resources |
| Calculator does not execute | Check whether the model requested a tool call and inspect server logs |
| Port already in use | Run Uvicorn using another port, e.g. `--port 8001` |

---

# Limitations and Future Improvements

This project is intentionally kept small to demonstrate the core concepts of LLM integration and tool calling.

Potential improvements include:

- **Persistent Conversation Storage:** Replace the in-memory dictionary with SQLite or PostgreSQL.
- **Conversation Management:** Add endpoints to retrieve and clear conversation history.
- **Multiple Tools:** Integrate additional tools such as weather lookup, web search, or database queries.
- **Authentication:** Introduce user authentication and session ownership.
- **Asynchronous Processing:** Improve request handling using asynchronous endpoints.
- **Input Validation:** Introduce stricter request validation and calculator resource limits.
- **Frontend Integration:** Build a web-based chat interface.
- **Docker Support:** Containerize the backend for easier deployment.
- **Cloud Deployment:** Deploy the API using a suitable hosting platform and configure access to an LLM service.

---

# Learning Outcomes

By implementing this project, the following concepts are demonstrated:

1. Building REST APIs using FastAPI.
2. Validating incoming requests using Pydantic.
3. Running an LLM locally using Ollama.
4. Integrating an LLM into a Python backend.
5. Managing conversation history using session IDs.
6. Understanding LLM tool calling and function execution.
7. Implementing a calculator using Python AST.
8. Connecting external functions to an LLM workflow.
9. Testing backend endpoints using Swagger UI.

---

## License

This project is intended for educational and learning purposes. You may modify and extend it according to your requirements.

## AUTHOR
Muhammad Iqram