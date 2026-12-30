
from fastapi import FastAPI
from pydantic import BaseModel
from ollama import chat

from calculator import calculate

app = FastAPI(title="AI Chatbot API")

# Temporary conversation storage
conversation_history = {}

# Request structure
class ChatRequest(BaseModel):
    session_id: str
    message: str


# Calculator tool definition
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate mathematical expressions",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression"
                    }
                },
                "required": ["expression"]
            }
        }
    }
]


@app.post("/chat")
def chat_endpoint(request: ChatRequest):

    session_id = request.session_id

    # Create history for new sessions
    if session_id not in conversation_history:
        conversation_history[session_id] = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Use the calculator tool for mathematical "
                    "calculations whenever appropriate."
                )
            }
        ]

    history = conversation_history[session_id]

    # Add user message
    history.append({
        "role": "user",
        "content": request.message
    })

    # Ask the LLM
    response = chat(
        model="qwen2.5:3b",
        messages=history,
        tools=tools
    )

    # Handle tool calls
    while response.message.tool_calls:

        history.append(response.message)

        for tool_call in response.message.tool_calls:

            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            if tool_name == "calculate":
                result = calculate(arguments["expression"])
            else:
                result = "Unknown tool"

            # Send tool result back to the LLM
            history.append({
                "role": "tool",
                "name": tool_name,
                "content": result
            })

        # Ask LLM to formulate final answer
        response = chat(
            model="qwen2.5:3b",
            messages=history,
            tools=tools
        )

    # Save final assistant response
    history.append(response.message)

    return {
        "session_id": session_id,
        "response": response.message.content
    }


@app.get("/")
def home():
    return {
        "message": "AI Chatbot API is running!"
    }
