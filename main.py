import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="GenAI Supply Chain Co-Pilot Backend")

# Initialize Gemini AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("Missing GEMINI_API_KEY in environment variables.")
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-3.6-flash')

def get_db_connection():
    try:
        conn = psycopg2.connect(
            os.getenv("DATABASE_URL"), 
            cursor_factory=RealDictCursor
        )
        return conn
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

class QueryRequest(BaseModel):
    question: str

@app.get("/inventory")
def get_inventory():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM inventory;")
        data = cursor.fetchall()
        return {"status": "success", "data": data}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        cursor.close()
        conn.close()

@app.post("/query")
def ask_copilot(payload: QueryRequest):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT * FROM inventory WHERE inventory_level < safety_stock;")
        critical_items = cursor.fetchall()
        context_str = str(critical_items)
        
        system_prompt = (
            "You are a supply chain risk advisor for an EV manufacturing plant. "
            "Analyze the following list of critical inventory shortages. "
            "When given a user's question, diagnose the root cause and recommend a corrective action in exactly 3 sentences.\n\n"
            f"Critical Inventory Data:\n{context_str}\n\n"
            f"User Question: {payload.question}"
        )
        
        response = model.generate_content(system_prompt)
        
        return {
            "question": payload.question,
            "answer": response.text
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()