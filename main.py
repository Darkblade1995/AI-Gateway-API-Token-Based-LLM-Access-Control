from fastapi import FastAPI, Depends
from auth import verify_api_key
from llm import generate_response
from fastapi import FastAPI, Depends

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Gateway API running"}



@app.post("/generate")
def generate(prompt: str, api_key: str = Depends(verify_api_key)):
    response = generate_response(prompt)
    return {"response": response}