# Offline Customer Support Chatbot (Ollama + Llama 3.2)

This project implements an **offline customer support chatbot** for an e-commerce platform using **Ollama** and the **Llama 3.2 (3B)** language model.

The chatbot processes customer queries such as order tracking, returns, payments, and account issues — all **without using any external APIs**, ensuring complete **data privacy**.

---

## Features

- Runs completely **offline**
- Uses **Llama 3.2 (3B)** via Ollama
- Implements **Zero-Shot and One-Shot prompting**
- Handles **20 real-world customer queries**
- Performs **manual evaluation and comparison**
- Logs results in structured format

---

## Prompting Techniques

### 🔹 Zero-Shot Prompting
- No examples provided
- Relies on instructions only
- Produces more detailed responses

### 🔹 One-Shot Prompting
- Includes one example
- Improves response structure and consistency
- Produces concise answers

---

## Tech Stack

- Python
- Ollama
- Llama 3.2 (3B)
- Requests
- HuggingFace Datasets
- Docker

---

## Project Structure

offline-chatbot-ollama/  
├── chatbot.py  
├── Dockerfile  
├── docker-compose.yml  
├── README.md  
├── setup.md  
├── report.md  
├── requirements.txt  
├── prompts/  
│   ├── zero_shot_template.txt  
│   └── one_shot_template.txt  
└── eval/  
    └── results.md  

---

## Setup & Installation

Follow the instructions in:

`setup.md`

---

## How to Run

1. Start Docker services:
   docker-compose up -d  

2. Pull the model:
   docker exec -it ollama ollama pull llama3.2:3b  

3. Run the chatbot:
   python chatbot.py  

---

##  Results

- All responses are logged in:
  eval/results.md  

- Evaluation metrics:
  - Relevance
  - Coherence
  - Helpfulness

---

##  Key Findings

- Zero-Shot prompting produced **more detailed and helpful responses**
- One-Shot prompting produced **more structured and concise responses**
- Both methods performed well in relevance

---

##  Limitations

- No access to real-time customer or order data
- Small model size (3B) limits reasoning ability
- Manual evaluation may introduce bias

---

##  Future Improvements

- Add Few-Shot prompting
- Use larger models (7B+)
- Integrate with real backend APIs
- Automate evaluation process

---

##  Conclusion

This project demonstrates that **local LLMs can effectively power customer support systems** while ensuring data privacy.

It highlights the trade-off between **response detail (Zero-Shot)** and **response structure (One-Shot)**.

---
