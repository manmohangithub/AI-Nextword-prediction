from transformers import BertTokenizer, BertForMaskedLM
from transformers import DataCollatorForLanguageModeling
from transformers import Trainer, TrainingArguments
from datasets import Dataset

# Load tokenizer
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

# Load dataset
with open("data.txt", "r") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]

dataset = Dataset.from_dict({"text": lines})

# Tokenize
def tokenize(example):
    return tokenizer(example["text"], truncation=True, padding="max_length", max_length=32)

tokenized_dataset = dataset.map(tokenize, batched=True, remove_columns=["text"])

# Masking strategy
data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=True,
    mlm_probability=0.15
)

# Load model
model = BertForMaskedLM.from_pretrained("bert-base-uncased")

# Training settings (light for your laptop)
training_args = TrainingArguments(
    output_dir="./bert_model",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    logging_steps=50,
    save_strategy="no"
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=data_collator
)

# Train
trainer.train()

# Save
model.save_pretrained("./bert_model")
tokenizer.save_pretrained("./bert_model")

print("✅ BERT training completed!")