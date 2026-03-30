# Offline Customer Support Chatbot using Ollama and Llama 3.2

## 1. Introduction

The goal of this project is to build an offline customer support chatbot for an e-commerce platform using Ollama and the Llama 3.2 (3B) language model. This chatbot simulates real-world customer service scenarios such as order tracking, returns, payments, and account issues.

A key focus of this project is ensuring **data privacy** by running the model locally instead of relying on cloud-based APIs. Additionally, this project compares two prompt engineering techniques — **Zero-Shot** and **One-Shot prompting** — to evaluate which produces better responses.

---

## 2. Methodology

### 2.1 Dataset and Query Preparation

The customer queries used in this project were adapted from the Ubuntu Dialogue Corpus. Technical support queries were manually rewritten into realistic e-commerce scenarios such as:

- "How do I track my order?"
- "My discount code is not working."
- "Can I return a product after 30 days?"

A total of **20 customer queries** were created for evaluation.

---

### 2.2 Prompt Engineering

Two prompting strategies were used:

#### Zero-Shot Prompting
- The model was given instructions and a query without any examples.
- Relies entirely on the model’s understanding.

#### One-Shot Prompting
- A single example (query + response) was included in the prompt.
- Helps guide the tone and structure of responses.

---

### 2.3 Evaluation Criteria

Each response was evaluated manually based on the following metrics:

- **Relevance (1–5):** How well the response answers the query  
- **Coherence (1–5):** Clarity and readability of the response  
- **Helpfulness (1–5):** Practical usefulness of the response  

---

## 3. Results & Analysis

### 3.1 Average Scores

| Method     | Relevance | Coherence | Helpfulness |
|------------|----------|-----------|-------------|
| Zero-Shot  | 4.9      | 5.0       | 4.7         |
| One-Shot   | 5.0      | 4.6       | 4.6         |

---

### 3.2 Observations

- **Zero-Shot responses**
  - More detailed and conversational
  - Provided step-by-step guidance
  - Slightly more helpful overall

- **One-Shot responses**
  - More concise and direct
  - Better structured due to example guidance
  - Sometimes lacked depth

- Both methods performed **very well in relevance**, consistently answering queries correctly.

---

### 3.3 Example Insights

- For queries like *“How do I track my order?”*, both methods performed equally well.
- For more complex queries, Zero-Shot responses were more descriptive.
- One-Shot responses were faster to read but occasionally less informative.

---

## 4. Conclusion

This project demonstrates that it is feasible to build an effective offline customer support chatbot using Ollama and Llama 3.2.

- **Zero-Shot prompting** performed slightly better in terms of helpfulness and user experience.
- **One-Shot prompting** improved consistency and response formatting.

Overall, **Zero-Shot prompting is better suited for detailed customer support**, while **One-Shot prompting is useful for concise responses**.

---

## 5. Limitations

- The model does not have access to real-time order or customer data.
- Responses are based only on prompt context.
- Small model size (3B) limits reasoning ability.
- Some responses may be generic or slightly repetitive.

---

## 6. Future Improvements

- Implement **Few-Shot prompting** for better accuracy
- Integrate with a **real database or API**
- Use a larger model (e.g., 7B or higher)
- Automate evaluation using LLM-based scoring tools

---

## 7. Summary

This project successfully demonstrates:
- Offline deployment of an LLM using Ollama  
- Practical use of prompt engineering  
- Performance comparison of Zero-Shot vs One-Shot prompting  

It highlights the potential of local AI systems for **privacy-focused customer support solutions**.

---