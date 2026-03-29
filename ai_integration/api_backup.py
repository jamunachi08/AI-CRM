# import frappe
# import requests

# @frappe.whitelist()
# def ask_chatgpt(prompt):
#     api_key = frappe.conf.get("openai_api_key")
#     if not api_key:
#         return "OpenAI API key not found in site_config.json"

#     url = "https://api.openai.com/v1/chat/completions"
#     headers = {
#         "Authorization": f"Bearer {api_key}",
#         "Content-Type": "application/json"
#     }
#     payload = {
#         "model": "gpt-4o-mini",
#         "messages": [{"role": "user", "content": prompt}]
#     }

#     try:
#         response = requests.post(url, json=payload, headers=headers, timeout=30)
#         data = response.json()

#         if "choices" in data:
#             return data["choices"][0]["message"]["content"]
#         elif "error" in data:
#             return f"OpenAI API Error: {data['error'].get('message', str(data['error']))}"
#         else:
#             return f"Unexpected API response: {data}"

#     except Exception as e:
#         return f"Request Exception: {str(e)}"

# import frappe
# import requests
# import random

# @frappe.whitelist()
# def ask_chatgpt(prompt):
#     """
#     Mock ChatGPT response if API key is missing or quota exceeded
#     """
#     api_key = frappe.conf.get("openai_api_key")

#     # MOCK MODE: No API key or want to test without balance
#     if not api_key or "sk-" not in api_key:
#         # Return a fake AI response
#         responses = [
#             "Hello! This is a test response from ChatGPT.",
#             "Sure, I can help you with that (mock response).",
#             "This is a demo response — no API call needed."
#         ]
#         import random
#         return random.choice(responses)

#     # REAL API CALL (if you have a valid key)
#     url = "https://api.openai.com/v1/chat/completions"
#     headers = {
#         "Authorization": f"Bearer {api_key}",
#         "Content-Type": "application/json"
#     }
#     payload = {
#         "model": "gpt-4o-mini",
#         "messages": [{"role": "user", "content": prompt}]
#     }

#     try:
#         response = requests.post(url, json=payload, headers=headers, timeout=30)
#         data = response.json()
#         if "choices" in data:
#             return data["choices"][0]["message"]["content"]
#         elif "error" in data:
#             return f"OpenAI API Error: {data['error'].get('message', str(data['error']))}"
#         else:
#             return f"Unexpected API response: {data}"

#     except Exception as e:
#         return f"Request Exception: {str(e)}"


# import frappe
# import google.generativeai as genai

# @frappe.whitelist()
# def ask_gemini(prompt, temperature=0.7):
#     # 1. Fetch settings
#     settings = frappe.get_single("Gemini Settings")
#     api_key = settings.get_password("api_key")
#     model_name = settings.model_name or "gemini-1.5-flash"

#     if not api_key:
#         frappe.throw("Please set the Gemini API Key in Gemini Settings.")

#     try:
#         # 2. Setup Google AI
#         genai.configure(api_key=api_key)
#         model = genai.GenerativeModel(model_name)
        
#         # 3. Get Response
#         response = model.generate_content(prompt)
#         return response.text
    
#     except Exception as e:
#         frappe.log_error(message=frappe.get_traceback(), title="Gemini Integration Error")
#         return f"Error: {str(e)}"


import frappe
import requests

@frappe.whitelist()
def ask_gemini(message):
    api_key = "YOUR_GEMINI_API_KEY"

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": message}
                ]
            }
        ]
    }

    response = requests.post(url, json=payload)

    if response.status_code == 200:
        data = response.json()
        try:
            return data['candidates'][0]['content']['parts'][0]['text']
        except:
            return "No response from Gemini."
    else:
        return f"Error: {response.text}"