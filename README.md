# Domain Name Generation & Evaluation – AI Engineer Homework

## Overview

This project provides a full pipeline for generating, evaluating, and safety-checking business domain names using a fine-tuned Llama3 model and a FastAPI deployment.

---

## Project Structure

```
.
├── experiments.ipynb
├── domain_dataset_.json
└── fastapi-deployment/
    ├── app/
    │   ├── main.py
    │   ├── api/endpoints.py
    │   ├── models/domain.py
    │   ├── services/generator.py
    │   └── utils/safety_filter.py
    ├── requirements.txt
    ├── Dockerfile
    └── README.md
```

---

## 1. Experiments Notebook (`experiments.ipynb`)

- **Fine-tuning Llama3:**  
  Contains all code used for fine-tuning the Llama3 model on the domain name generation task, using a synthetic dataset.
- **Inference Experiments:**  
  Includes tests and analysis of the fine-tuned model's performance on various prompts.
- **Edge Case Discovery & Analysis:**  
  Protocol for analyzing edge cases and unexpected model behaviors.
- **Open Source LLM Comparison:**  
  Benchmarks and tests of several open-source LLMs for the domain name generation task.

---

## 2. API Deployment (`fastapi-deployment/`)

- **FastAPI Application:**  
  Exposes the following features:
  - Domain name generation from a business description.
  - Automatic evaluation of generated domains (using Gemini).
  - Safety check of user input (content filter).
- **Code Organization:**
  - `services/generator.py`: domain generation and scoring logic.
  - `utils/safety_filter.py`: user input safety checking.
  - `api/endpoints.py`: FastAPI endpoints.
  - `main.py`: application entry point.
- **Dockerfile:**  
  For easy containerized deployment.

---

## 3. Running the API Locally

```bash
cd fastapi-deployment
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## 4. Usage

- **Main endpoint:**  
  `/generate-domains`  
  Accepts a business description, returns a list of suggested domains with confidence scores, and checks input safety.

---

## 5. Notes

- Gemini API keys must be set as environment variables for production use.
- The fine-tuned Llama3 model is loaded automatically when the API starts.
- See the notebook for full methodology and analysis details.

---

## Author

Achref – AI Engineer Homework