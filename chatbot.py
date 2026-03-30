import requests
import json
import time

OLLAMA_ENDPOINT = "http://ollama:11434/api/chat"
MODEL_NAME = "llama3.2:3b"

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return response.json()["message"]["content"].strip()
    except Exception as e:
        return f"Error: {e}"


# Load templates
with open("prompts/zero_shot_template.txt") as f:
    zero_template = f.read()

with open("prompts/one_shot_template.txt") as f:
    one_template = f.read()

queries = [
"How do I track my order?",
"My discount code is not working.",
"Can I return a product after 30 days?",
"How long does shipping take?",
"Where can I see my order history?",
"I received a damaged product.",
"Can I change my delivery address?",
"What payment methods do you accept?",
"How do I cancel my order?",
"When will my refund be processed?",
"Do you offer cash on delivery?",
"Why was my payment declined?",
"Can I exchange my item?",
"How do I contact customer support?",
"Is international shipping available?",
"What is your return policy?",
"Can I apply multiple coupons?",
"Why is my order delayed?",
"How do I reset my account password?",
"Are there any ongoing offers?"
]

# Wait for Ollama to start
print("Waiting for Ollama...")
time.sleep(15)

with open("eval/results.md", "w", encoding="utf-8") as file:
    file.write("| Query # | Customer Query | Method | Response | Relevance | Coherence | Helpfulness |\n")
    file.write("|--------|----------------|--------|----------|-----------|-----------|-------------|\n")

    for i, query in enumerate(queries, start=1):

        zero_prompt = zero_template.replace("{query}", query)
        one_prompt = one_template.replace("{query}", query)

        zero_response = query_ollama(zero_prompt)
        one_response = query_ollama(one_prompt)

        file.write(f"| {i} | {query} | Zero-Shot | {zero_response} |  |  |  |\n")
        file.write(f"| {i} | {query} | One-Shot | {one_response} |  |  |  |\n")

print("Results saved in eval/results.md")