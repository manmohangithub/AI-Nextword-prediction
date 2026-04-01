from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import BertTokenizer, BertForMaskedLM
import torch

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained model
tokenizer = BertTokenizer.from_pretrained("./bert_model")
model = BertForMaskedLM.from_pretrained("./bert_model")

class InputText(BaseModel):
    text: str

@app.post("/predict")
def predict(data: InputText):
    text = data.text.strip().lower()

    if not text:
        return {"suggestions": []}

    masked_text = text + " [MASK]"

    inputs = tokenizer(masked_text, return_tensors="pt")

    mask_index = (inputs["input_ids"] == tokenizer.mask_token_id).nonzero(as_tuple=True)[1]

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    mask_logits = logits[0, mask_index, :]

    top_tokens = torch.topk(mask_logits, 5, dim=1).indices[0].tolist()

    suggestions = [tokenizer.decode([token]).strip() for token in top_tokens]

    return {"suggestions": suggestions}