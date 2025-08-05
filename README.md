# Domain Name Generation & Evaluation – AI Engineer Homework

## 🚀 Overview

This project delivers a robust, end-to-end pipeline for **generating**, **evaluating**, and **safety-checking** business domain names using a fine-tuned Llama3 model and a production-ready FastAPI deployment.  
It covers dataset creation, model training, benchmarking, edge case analysis, and a ready-to-use API for real-world integration.

---

## 🗂️ Project Structure

```
.
├── experiments.ipynb              # All experiments, data generation, fine-tuning, and evaluation
├── domain_dataset_.json           # Synthetic dataset for training and evaluation
└── fastapi-deployment/
    ├── app/
    │   ├── main.py                # FastAPI app entry point
    │   ├── api/endpoints.py       # API endpoints (domain generation, evaluation)
    │   ├── models/domain.py       # Pydantic models for request/response
    │   ├── services/generator.py  # Domain generation and scoring logic
    │   └── utils/safety_filter.py # User input safety checking (Gemini)
    ├── requirements.txt           # API dependencies
    ├── Dockerfile                 # Containerization for deployment
    └── README.md
```

---

## 1️⃣ Experiments Notebook (`experiments.ipynb`)

- **Synthetic Dataset Creation:**  
  Code to generate a realistic, diverse dataset of business descriptions and valid domain names.
- **Fine-tuning Llama3:**  
  Full pipeline for fine-tuning Llama3 on the domain generation task, including LoRA/QLoRA setup.
- **LLM Benchmarking:**  
  Comparison of open-source LLMs (Llama3, Qwen, Gemma, etc.) for the task, with automated and human-in-the-loop evaluation.
- **Evaluation Protocol:**  
  Automated metrics (accuracy, F1, confusion matrix) and LLM-as-a-Judge scoring using Gemini.
- **Edge Case Discovery:**  
  Systematic analysis of model weaknesses and recommendations for improvement.

---

## 2️⃣ API Deployment (`fastapi-deployment/`)

- **FastAPI Application:**  
  - `/generate-domains`: Generate and evaluate domain names from a business description.
  - Input safety filter using Gemini (blocks unsafe or prohibited content).
  - Returns domain suggestions with confidence scores and explanations.
- **Code Organization:**
  - `services/generator.py`: Loads the fine-tuned Llama3 model and generates domains.
  - `utils/safety_filter.py`: Uses Gemini to check for unsafe input.
  - `api/endpoints.py`: REST API endpoints.
  - `main.py`: FastAPI app entry point.
- **Dockerfile:**  
  Build and deploy the API as a container for production use.

---

## ▶️ Quickstart: Running the API Locally

```bash
cd fastapi-deployment
pip install -r requirements.txt
# Set your Gemini API key in the environment:
export GOOGLE_API_KEY=your_gemini_api_key
uvicorn app.main:app --reload
```

---

## 📡 Usage Example

**Request:**
```http
POST /generate-domains
Content-Type: application/json

{
  "business_description": "A premium subscription box for high-quality, single-origin coffee beans."
}
```

**Response:**
```json
{
  "suggestions": [
    {"domain": "beancrate.com", "score": 0.92},
    {"domain": "originbrew.io", "score": 0.89},
    ...
  ],
  "status": "success"
}
```

- Unsafe or inappropriate input will be blocked by the safety filter.

---

## 📝 Notes

- **API keys:**  
  Set your Gemini API key as an environment variable (`GOOGLE_API_KEY`).  
  Never commit secrets or `.env` files to version control.
- **Model loading:**  
  The fine-tuned Llama3 model is loaded automatically when the API starts.
- **Reproducibility:**  
  All experiments and evaluation protocols are documented in the notebook.
- **Extensibility:**  
  The pipeline can be adapted to other LLMs or business naming tasks.

---

## 👨‍💻 Author

Achref – AI Engineer Homework

---

*For full methodology, experiments, and analysis, see `experiments.ipynb`.*