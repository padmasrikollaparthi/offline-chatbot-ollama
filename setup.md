# Setup Guide – Offline Customer Support Chatbot (Docker Version)

This guide explains how to set up and run the Offline Customer Support Chatbot using Docker, Ollama, and Llama 3.2.

---

## 1. Prerequisites

Make sure you have the following installed:

- Docker
- Docker Compose
- Git

Verify installation:

docker --version  
docker-compose --version  

---

## 2. Clone the Repository

git clone <your-repo-url>  
cd offline-chatbot-ollama  

---

## 3. Start Ollama Service (Docker)

docker-compose up -d  

This will start the Ollama server and expose the API at:  
http://localhost:11434  

---

## 4. Pull the Llama 3.2 Model

docker exec -it ollama ollama pull llama3.2:3b  

---

## 5. Verify Model is Working

docker exec -it ollama ollama run llama3.2:3b  

Type any message to test.  
Exit using:

/bye  

---

## 6. Set Up Python Environment

python -m venv venv  

### Activate environment

Windows:
venv\Scripts\activate  

macOS/Linux:
source venv/bin/activate  

---

## 7. Install Dependencies

pip install -r requirements.txt  

---

## 8. Run the Chatbot

python chatbot.py  

---

## 9. Output

Results will be saved in:

eval/results.md  

---

## 10. Project Structure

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

## 11. Troubleshooting

Ollama not running:
docker ps  

Restart container:
docker-compose up -d  

Connection issue:
Ensure API is running at http://localhost:11434  

Slow responses:
This is normal for local CPU-based models  

---

## 12. Stop Services

docker-compose down  

---

## 13. Notes

- Runs completely offline  
- No external API calls  
- Ensures data privacy  
- Docker ensures consistent environment  

---