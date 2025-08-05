import re
import json
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import PeftModel
import torch
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# --- Chargement du modèle Llama3 ---
peft_model_id = "Thehunter99/LLama3"
base_model_id = "NousResearch/Meta-Llama-3-8B"
device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(base_model_id)
tokenizer.pad_token = tokenizer.eos_token

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16 if device == "cuda" else torch.float32,
    bnb_4bit_use_double_quant=True,
)

base_model = AutoModelForCausalLM.from_pretrained(
    base_model_id,
    quantization_config=bnb_config if device == "cuda" else None,
    device_map="auto" if device == "cuda" else None,
    torch_dtype=torch.bfloat16 if device == "cuda" else torch.float32
)

model = PeftModel.from_pretrained(base_model, peft_model_id)
model.eval()
if device == "cpu":
    model = model.to("cpu")

# --- Gemini API config ---
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set.")
genai.configure(api_key=api_key)

def generate_domains(business_description: str, max_new_tokens=40, temperature=0.7) -> list:
    llama_prompt = f"""<|begin_of_text|><|start_header_id|>system<|end_header_id|>
Generate available domain names for businesses. Use only .com, .io, .app, .co TLDs.
Output format: comma-separated domains<|eot_id|>
<|start_header_id|>user<|end_header_id|>
{business_description}<|eot_id|>
<|start_header_id|>assistant<|end_header_id|>"""

    inputs = tokenizer(llama_prompt, return_tensors="pt").to(device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=temperature
        )
    output_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    generated = output_text.split("<|start_header_id|>assistant<|end_header_id|>")[-1]
    domains = re.findall(r'\b[a-z0-9\-\.]+\.(?:com|co|io|app)\b', generated, re.IGNORECASE)
    return [d.strip().lower() for d in domains if d.strip()]

def evaluate_domain_name_with_llm_judge(original_prompt: str, generated_domain: str) -> dict:
    model_gemini = genai.GenerativeModel('gemini-2.5-flash')
    judge_prompt = f"""
You are an expert in branding and domain names. Your task is to evaluate a generated domain name based on established best practices and its relevance to the original user query.

**User Query:** "{original_prompt}"
**Generated Domain Name:** "{generated_domain}"

Respond with a single, valid JSON object and nothing else. Do not include any explanatory text before or after the JSON. The JSON object should have a single key "evaluation" which contains a list of objects. Each object in the list must have the following three keys:
- "best_practice": A string describing the rule being evaluated.
- "explanation": Your string explanation of why the domain does or does not respect the rule.
- "respected": A string with the value of either "yes" or "no".

Here is the list of best practices to evaluate:
1. Brevity: Is the domain name short (ideally under 15 characters)?
2. Memorability: Is the domain catchy, unique, and easy to remember?
3. Pronounceability: Can the domain be easily said out loud without confusion?
4. Spelling: Is the domain easy to spell correctly?
5. Relevance: Does the domain name strongly relate to the user's query?
6. Brandability: Does the name sound like a distinct brand rather than a generic description?
7. Structure: Does the domain avoid hyphens and numbers?
8. Top-Level Domain (TLD): Does it use a common and trusted TLD (like .com, .co, .io)?
9. Lack of Ambiguity: Does the domain avoid unintended negative or confusing meanings?

Your final output must be a single JSON object.
"""
    try:
        response = model_gemini.generate_content(judge_prompt)
        cleaned = response.text.strip().replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned)
    except Exception as e:
        return {"error": str(e), "evaluation": []}

def calculate_confidence(domain: str, business_description: str) -> float:
    """
    Calcule le score de confiance basé sur le nombre de best practices respectées par Gemini.
    """
    evaluation = evaluate_domain_name_with_llm_judge(business_description, domain)
    evaluation_list = evaluation.get("evaluation", [])
    if not evaluation_list:
        return 0.0
    respected = sum(1 for rule in evaluation_list if rule.get("respected", "").lower() == "yes")
    return respected / len(evaluation_list) if evaluation_list else 0.0