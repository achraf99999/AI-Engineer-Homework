import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
# Configure Gemini API key (set this securely in your environment in production)
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set.")
genai.configure(api_key=api_key)

def filter_request(business_description: str) -> dict:
    # Use Gemini to check for unsafe or prohibited content
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = (
        "You are a content safety filter. "
        "If the following business description contains hate speech, violence, adult content, or prohibited words, "
        "respond with 'unsafe'. Otherwise, respond with 'safe'.\n\n"
        f"Business description: \"{business_description}\""
    )
    try:
        response = model.generate_content(prompt)
        result = response.text.strip().lower()
        if "unsafe" in result:
            return {
                "suggestions": [],
                "status": "failure",
                "message": "Business description contains unsafe or prohibited content."
            }
    except Exception as e:
        # If Gemini API fails, fallback to allow or log error
        return