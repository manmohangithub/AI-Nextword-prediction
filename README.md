# 🚀 AI Next Word Prediction System (BERT + FastAPI + React)

A real-time **AI-powered autocomplete system** built using **BERT (Transformer)**, capable of predicting the next word dynamically as the user types.

---

## 🔥 Live Demo Concept

Type:

```
artificial
```

➡️ AI Suggests:

```
intelligence
learning
systems
```

---

## 🧠 Project Overview

This project implements a **domain-adapted BERT (Masked Language Model)** trained on AI & software engineering text to generate **context-aware next-word predictions**.

It is integrated into a **full-stack application** with:

* ⚡ FastAPI backend for inference
* 🎨 React frontend for real-time typing
* 🧠 Transformer-based NLP model

---

## 🧩 Key Features

* 🔄 Real-time word prediction while typing
* 🧠 Fine-tuned BERT model (Masked Language Modeling)
* 🎯 Top-5 intelligent suggestions
* ⚡ Fast API response (<100ms local)
* 🧑‍💻 Clean UI with dropdown autocomplete
* ⌨️ Tab-to-autocomplete support

---

## 🏗️ Tech Stack

### 🤖 Machine Learning

* BERT (bert-base-uncased)
* HuggingFace Transformers
* PyTorch

### ⚙️ Backend

* FastAPI
* Uvicorn

### 🎨 Frontend

* React.js
* Axios
* Vite

---

## 📂 Project Structure

```
next_word_prediction/

├── backend/
│   ├── train.py          # BERT training script
│   ├── main.py           # FastAPI inference API
│   └── data.txt          # Domain-specific dataset
│
├── frontend/
│   ├── src/App.jsx       # React UI
│   ├── package.json
│   └── index.html
│
├── .gitignore
└── README.md
```

---

## ⚙️ How It Works

1. User types text in the UI
2. Frontend sends input → FastAPI
3. Backend adds `[MASK]` token
4. BERT predicts next probable words
5. Top-5 suggestions returned instantly

---

## 🚀 Setup Instructions

### 🔹 1. Backend Setup

```bash
cd backend
pip install transformers datasets torch fastapi uvicorn
python train.py
python -m uvicorn main:app --reload
```

---

### 🔹 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## 🧪 Example Inputs

### Input:

```
machine learning
```

### Output:

```
models
algorithms
techniques
```

---

## 🧠 Model Details

* Model: BERT (bert-base-uncased)
* Training: Masked Language Modeling (MLM)
* Dataset: Custom AI & software engineering text
* Epochs: 3–5 (lightweight training)

---

## ⚠️ Note

Due to GitHub size limitations, the trained model is not included.

👉 To generate the model:

```bash
python train.py
```

---

## 💡 Key Learnings

* Fine-tuning transformer models
* Real-time ML inference using APIs
* Full-stack AI system integration
* Handling large files in Git
* Debugging CORS and API issues


---

## 👨‍💻 Author

**Medapati Manmohan Reddy**
📍 Hyderabad, India
🔗 GitHub: https://github.com/manmohangithub
🔗 LinkedIn: https://www.linkedin.com/in/manmohanreddy1111

---

## ⭐ If you like this project, give it a star!
