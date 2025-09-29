# OpenAI Chat API with FastAPI

A simple API that lets you chat with OpenAI's GPT model using FastAPI.

## What You Need

- Python 3.8 or newer
- An OpenAI API key (get it from [OpenAI's website](https://platform.openai.com/api-keys))
- VS Code (recommended) or any code editor

## Quick Start Guide

### 1. First Time Setup

Open Terminal in VS Code and run these commands:

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it (on Mac)
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Set Up Your API Key

Create a file named `.env` and add your OpenAI API key:

```bash
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

### 3. Start the API

```bash
# Make sure your virtual environment is active
source venv/bin/activate

# Start the server
uvicorn main:app --reload
```

You should see a message saying the server is running!

## Try It Out!

Once the server is running, you can:

1. Open http://localhost:8000/docs in your browser to see the API documentation

2. Test if the API is working:
```bash
curl http://localhost:8000/api/v1/health
```

3. Ask the AI a question:
```bash
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Tell me a joke"}'
```

## Example Chat

Send this (Request):
```json
{
    "prompt": "Tell me a joke",
    "max_tokens": 100,
    "temperature": 0.7
}
```

Get back (Response):
```json
{
    "response": "Why did the computer go to the doctor? Because it had a virus!",
    "status": "success"
}
```

## Need Help?

If you get stuck:
1. Make sure your virtual environment is activated (you should see `(venv)` in your terminal)
2. Check if your `.env` file has the correct API key
3. Try restarting the server
4. Make sure all the required packages are installed

## Common Issues and Fixes

1. "Command not found: uvicorn"
   - Solution: Run `pip install uvicorn`

2. "No module named 'fastapi'"
   - Solution: Run `pip install fastapi`

3. "Invalid API key"
   - Solution: Check your `.env` file has the correct API key

## API Endpoints

### POST /api/v1/generate
Generate a response using OpenAI's API.

Request Body:
```json
{
    "prompt": "string",
    "max_tokens": int (optional, default: 1000),
    "temperature": float (optional, default: 0.7)
}
```

Response:
```json
{
    "response": "string",
    "status": "string"
}
```

### GET /api/v1/health
Check the API health status.

Response:
```json
{
    "status": "healthy"
}
```

## Error Handling

The API returns appropriate HTTP status codes:
- 200: Successful response
- 400: Bad request (invalid parameters)
- 500: Server error (OpenAI API issues)

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| OPENAI_API_KEY | Your OpenAI API key | Required |
| MODEL_NAME | OpenAI model to use | gpt-4o-mini|
| MAX_TOKENS | Maximum tokens in response | 1000 |
| TEMPERATURE | Response randomness (0-1) | 0.7 |