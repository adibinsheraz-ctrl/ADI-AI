from fastapi import FastAPI, HTTPException
import os
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from app.services.llm import get_ai_response
from app.services.search import search_web, format_search_results

load_dotenv()

app = FastAPI(title="ADI Backend")

# CORS configuration for production
origins = [
    "*",  # Allow all origins for now - you can restrict this later
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "ADI Brain is active", "environment": "production"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": "2024-01-03T12:00:00Z"}

@app.post("/chat")
def chat(request: dict):
    try:
        message = request.get("message", "")
        history = request.get("history", [])
        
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

        return {"response": response_text}
    
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error. Please try again.")
