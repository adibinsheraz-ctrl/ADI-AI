from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from app.services.llm import get_ai_response
from app.services.search import search_web, format_search_results

load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/')
def read_root():
    return {"status": "online", "message": "ADI Brain is active", "environment": "production"}

@app.route('/health')
def health_check():
    return {"status": "healthy", "timestamp": "2024-01-03T12:00:00Z"}

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "")
        history = data.get("history", [])
        
        # 1. First pass: Get intent or answer
        response_text = get_ai_response(message, history)
        
        # 2. Check for Search Protocol
        if response_text.startswith("SEARCH:"):
            query = response_text.replace("SEARCH:", "").strip()
            print(f"Agent requested search: {query}")
            
            # Perform search
            search_results = search_web(query)
            formatted_results = format_search_results(search_results)
            
            # 3. Second pass: Answer with context
            final_prompt = f"Context:\n{formatted_results}\n\nQuestion: {message}"
            response_text = get_ai_response(final_prompt, history)

        return jsonify({"response": response_text})
    
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        return jsonify({"error": "Internal server error. Please try again."}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)