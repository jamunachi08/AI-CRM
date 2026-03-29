# import frappe
# import google.generativeai as genai

# @frappe.whitelist()
# def get_gemini_response(prompt):
#     # Retrieve the working key from your test
#     api_key = "AIzaSyAWLGR-eJdmjjxwuprV2b2JPoONxvs4bTY"
    
#     try:
#         genai.configure(api_key=api_key)
#         # Using the specific 'latest' model that worked in your console
#         model = genai.GenerativeModel('models/gemini-flash-latest')
        
#         response = model.generate_content(prompt)
        
#         if response and response.text:
#             return response.text
#         else:
#             return "AI could not generate a response. Please check the prompt."
            
#     except Exception as e:
#         # Logs the error in the 'Error Log' doctype for debugging
#         frappe.log_error(frappe.get_traceback(), "Gemini AI Integration Error")
#         return f"Error: {str(e)}"


import frappe
import google.generativeai as genai

@frappe.whitelist()
def chat_with_gemini(message, history=None):
    settings = frappe.get_single("Gemini Settings")
    api_key = settings.get_password("api_key")
    model_name = settings.model_name or "gemini-1.5-flash"

    if not api_key:
        frappe.throw("Gemini API key missing")

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name)

        chat = model.start_chat(history=history or [])
        response = chat.send_message(message)

        return {
            "reply": response.text,
            "history": chat.history
        }

    except Exception:
        frappe.log_error(frappe.get_traceback(), "Gemini Chat Error")
        frappe.throw("AI chat failed. Check error log.")