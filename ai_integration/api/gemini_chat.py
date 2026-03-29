# import frappe
# import json
# import requests

# @frappe.whitelist()
# def chat_with_gemini(message):
#     api_key = (frappe.conf.get("gemini_api_key") or "AIzaSyCj4I1h-6Uuq1lUuHmrln83ApQJ8BICxOA").strip()



# import frappe
# import json
# import requests
# import time # Import time for sleep
# from frappe import _

# @frappe.whitelist()
# def chat_with_gemini(message, doc=None):
#     api_key = frappe.conf.get("gemini_api_key")
#     url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    
#     if not api_key:
#         return {"reply": "❌ **Config Error**: gemini_api_key not found in site_config.json."}

#     # Trim data to save tokens (Stay under the limit)
#     if isinstance(doc, str): doc = json.loads(doc)
#     essential = {
#         "id": doc.get("name"),
#         "total": doc.get("grand_total"),
#         "items": [{"n": i.get("name"), "q": i.get("qty"), "r": i.get("rate")} for i in doc.get("items", [])]
#     }

#     payload = {
#         "contents": [{"parts": [{"text": f"Context: {json.dumps(essential)}\n\nRequest: {message}"}]}]
#     }

#     # --- SMART RETRY LOOP ---
#     for attempt in range(3): 
#         response = requests.post(url, json=payload, params={'key': api_key}, timeout=20)
        
#         if response.status_code == 200:
#             raw_text = response.json()['candidates'][0]['content']['parts'][0]['text']
#             return {"reply": frappe.utils.md_to_html(raw_text)}
        
#         if response.status_code == 429:
#             time.sleep(2) # Wait 2 seconds and try again
#             continue
            
#         return {"reply": f"⚠️ API Error ({response.status_code})"}
    
#     return {"reply": "⚠️ **Rate Limit**: API is still busy after 3 retries. Please wait 30 seconds."}


import frappe
import google.generativeai as genai
import json

@frappe.whitelist()
def chat_with_gemini(message, doc_data):
    api_key = frappe.conf.get("gemini_api_key")
    if not api_key:
        frappe.throw("Missing API Key in site_config.json")

    genai.configure(api_key=api_key)

    # 1. Primary Model (The one with remaining quota)
    # Since your Gemini 3 is at 23/20, we use 2.5 Flash here.
    primary_model = 'gemini-2.5-flash'
    
    try:
        model = genai.GenerativeModel(primary_model)
        
        prompt = f"""
        Context: {json.dumps(doc_data)}
        Task: {message}
        Output: Clean HTML only. No Markdown.
        """

        response = model.generate_content(prompt)
        return {"reply": response.text.strip()}

    except Exception as e:
        err_msg = str(e)
        
        # 2. Strategic Error Handling
        if "429" in err_msg:
            return {
                "reply": """
                <div style='border: 1px solid #ffeeba; background: #fff3cd; padding: 15px; border-radius: 8px;'>
                    <b>Daily Quota Reached (20/20)</b><br>
                    You've hit the limit for the Free Tier. Gemini resets every 24 hours.
                    <br><br>
                    <i>Tip: Link a billing account in AI Studio to increase RPD to 1000+.</i>
                </div>
                """
            }
        
        frappe.log_error(err_msg, "Gemini API Error")
        return {"reply": f"<b>System Error:</b> {err_msg}"}