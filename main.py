from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Local LLM API")

class PromptRequest(BaseModel):
    prompt: str
    max_length: int = 100
    temperature: float = 0.7

class PromptResponse(BaseModel):
    response: str
    model: str = "dummy-local-llm"

@app.get("/")
async def root():
    return {"message": "Local LLM API is running", "docs": "/docs"}

@app.post("/generate", response_model=PromptResponse)
async def generate_text(request: PromptRequest):
    dummy_response = f"This is a simulated response to: '{request.prompt}' [max_length={request.max_length}, temp={request.temperature}]"
    return {
        "response": dummy_response,
        "model": "dummy-local-llm"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
