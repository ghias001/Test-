# AI-Powered FAQ Chatbot

This project is a simple web service that simulates an AI-powered FAQ chatbot, based on a workflow designed in n8n. It listens for a user's question, uses an AI model to understand the intent, looks up the answer in a local database (`faqs.csv`), and returns the answer.

## How It Works

1.  **The Ear (Webhook)**: A Flask web server listens for POST requests on the `/webhook` endpoint.
2.  **The Brain (AI)**: It takes the user's message and sends it to the OpenAI API to be converted into a simple search query.
3.  **The Library (Database)**: It looks up this search query in the `faqs.csv` file.
4.  **The Mouth (Response)**: It sends the answer found in the database back as the HTTP response.

## Setup and Usage

Follow these steps to get the chatbot running locally.

### 1. Prerequisites

- Python 3.7+
- `pip` for installing packages

### 2. Installation

Clone the repository and install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Set OpenAI API Key

This project requires an OpenAI API key to function. You need to set it as an environment variable.

**On macOS/Linux:**
```bash
export OPENAI_API_KEY='your_openai_api_key_here'
```

**On Windows:**
```bash
set OPENAI_API_KEY='your_openai_api_key_here'
```

> **Note:** If you do not set the API key, the application will run in a "mock" mode, which can only answer a few hardcoded questions.

### 4. Run the Server

Start the Flask web server with the following command:

```bash
python main.py
```

The server will start and listen on `http://127.0.0.1:5001`. You will see output in your terminal indicating that the server is running.

### 5. Interact with the Chatbot

You can send questions to the chatbot by making a POST request to the `/webhook` endpoint. You can use a tool like `curl` to do this from your terminal.

**Example Request:**

```bash
curl -X POST http://127.0.0.1:5001/webhook \
-H "Content-Type: application/json" \
-d '{"message": "What time do you close on Fridays?"}'
```

**Example Response:**

```json
{
  "answer": "Our clinic is open from 9 AM to 6 PM on Fridays."
}
```

Feel free to modify the `faqs.csv` file to add your own questions and answers!