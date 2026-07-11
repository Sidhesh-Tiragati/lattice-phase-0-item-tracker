from fastapi import FastAPI 
from pydantic import BaseModel, ValidationError
import ollama 

class item(BaseModel):
    item_name: str
    item_price: int

app = FastAPI()
@app.post("/Create_Item")
async def profile(item_data: item):
    return{"status": "item created", "item's data": item_data}

@app.post("/extract-item")
async def extract_item(text: str):
    max_retries = 3
    attempts = 0
    feedback = ""

    while attempts<max_retries:
        prompt = f"Extract the item and its price from this text: {text}"
        if feedback:
            prompt += f"\n\n correction from previous failed attempt: {feedback}"

        try:
            response = ollama.chat(model = 'llama3.2',
                                   messages = [{'role': 'user', 'content': prompt}],
                                   format = item.model_json_schema())

            raw_ai_text = response['message']['content']
            validated_item = item.model_validate_json(raw_ai_text)
            
            return{
                "status": "success",
                "attempts_used": attempts+1,
                "data": validated_item
            }
        except ValidationError as e:
            attempts +=1
            feedback = f"Your last output failed our pydantic validation check with error: {e}"
            print(f"Attempt {attempts} failed. Retrying...")

    return {"status": "Failure", "message": "The AI failed to format the data correctly after 3 attempts."}


