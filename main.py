from flask import Flask, request, jsonify
import os
import openai
from openai import OpenAI
import pandas as pd

# Initialize Flask App
app = Flask(__name__)

# --- The "Brain" 🧠 - OpenAI Integration ---
def get_search_query(user_message):
    """
    Uses OpenAI to convert a user's question into a simple search query.
    """
    # It's crucial to set your OpenAI API key as an environment variable.
    # For example, in your terminal: export OPENAI_API_KEY='your_key_here'
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("---")
        print("Warning: OPENAI_API_KEY environment variable not set.")
        print("Using mock 'Brain' for demonstration purposes.")
        print("---")
        if "hours" in user_message.lower():
            return "Friday hours"
        elif "cleaning" in user_message.lower():
            return "cost of cleaning"
        else:
            # A generic response if no keywords are matched in mock mode
            return user_message # Fallback to the original message as a query

    # With openai v1.x, you instantiate a client
    client = OpenAI(api_key=api_key)

    # This is the prompt structure from the user's guide
    system_prompt = """
You are a helpful assistant for a dental clinic. Your job is to analyze the following patient question and rephrase it into a simple search query that can be used to find an answer in a database. Do not answer the question yourself. Only provide the search query.

For example, if the user asks "What time do you guys close on Fridays?", you should output "Friday hours".
If the user asks "How much is a cleaning?", you should output "cost of cleaning".
"""

    try:
        # Using the new client-based API call
        response = client.chat.completions.create(
            model="gpt-4o",  # Or another model like gpt-3.5-turbo
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Here is the patient's question:\n{user_message}"}
            ],
            temperature=0.0, # Low temperature for deterministic output
            max_tokens=60
        )
        # Extracting the content from the new response object structure
        search_query = response.choices[0].message.content.strip()
        return search_query
    except Exception as e:
        print(f"An error occurred while contacting OpenAI: {e}")
        # Fallback in case of API error
        return "error_processing_request"


# --- The "Library" 📚 - FAQ Lookup ---
def find_answer_in_faqs(query):
    """
    Looks up the search query in the faqs.csv file.
    """
    try:
        faqs_df = pd.read_csv("faqs.csv")
        # Case-insensitive search
        answer_row = faqs_df[faqs_df['query'].str.lower() == query.lower()]
        if not answer_row.empty:
            return answer_row.iloc[0]['answer']
        else:
            return "Sorry, I couldn't find an answer for that. Please try asking in a different way."
    except FileNotFoundError:
        return "FAQ file not found. Please contact an administrator."


# --- The "Ear" 👂 & "Mouth" 👄 - Webhook Endpoint ---
@app.route('/webhook', methods=['POST'])
def webhook():
    """
    Listens for incoming messages, processes them, and responds.
    """
    data = request.get_json()

    if not data or 'message' not in data:
        return jsonify({"error": "Invalid request. 'message' key is required."}), 400

    user_message = data['message']

    # Step 1: Get search query from the "Brain"
    search_query = get_search_query(user_message)
    print(f"Generated search query: {search_query}")

    # Step 2: Find the answer in the "Library"
    answer = find_answer_in_faqs(search_query)
    print(f"Found answer: {answer}")

    # Step 3: Respond with the answer (The "Mouth")
    return jsonify({"answer": answer})


if __name__ == '__main__':
    # The server will run on http://127.0.0.1:5001
    app.run(host='0.0.0.0', port=5001, debug=True)
