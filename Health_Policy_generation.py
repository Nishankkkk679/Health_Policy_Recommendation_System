from google import genai
from google.genai import types
import pathlib

GOOGLE_API_KEY = "AIzaSyCYb3v6G1b8ObCyskSNyWtg4bkK4VZ43iw"
client = genai.Client(api_key=GOOGLE_API_KEY)

def create_prompt_with_user_info(user_info, user_question):
    return f"""
You are a healthcare policy sales agent. Based on the insurance policy document provided, recommend the most suitable policies matching the user's details.

User details:
Age: {user_info.get('age')}
Family type: {user_info.get('family_type')}
Number of dependents: {user_info.get('dependents')}
Special requirements: {user_info.get('special_requirements')}

Answer the user's question clearly and concisely:
User question: "{user_question}"

Limit your response to relevant policy recommendations only.
"""

def query_gemini_with_pdf(pdf_path, prompt):
    filepath = pathlib.Path(pdf_path)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(
                data=filepath.read_bytes(),
                mime_type="application/pdf"
            ),
            prompt
        ]
    )
    return response.text

def healthcare_policy_agent(pdf_path):
    print("Welcome to HealthSecure Insurance Advisor.")
    user_info = {}

    user_info['age'] = input("Please enter your age: ").strip()
    user_info['family_type'] = input("Family coverage type (individual/family): ").strip().lower()
    user_info['dependents'] = input("Number of dependents (0 if none): ").strip()
    user_info['special_requirements'] = input("Any special requirements (e.g., senior health, dental care)? If none, type 'none': ").strip()

    continue_chat = True

    while continue_chat:
        user_question = input("\nAsk your question about health insurance policies: ").strip()
        prompt = create_prompt_with_user_info(user_info, user_question)
        response = query_gemini_with_pdf(pdf_path, prompt)

        print("\nAgent response:\n", response)

        cont = input("\nDo you have any more questions? (yes/no): ").strip().lower()
        if cont not in ['yes', 'y']:
            continue_chat = False

    print("\nThank you for using HealthSecure Insurance Advisor. Have a great day!")

if __name__ == "__main__":
    pdf_path = "C:/Users/nishank.jain/OneDrive - Fractal Analytics Limited/Desktop/GenAI/Health_Policy_Recommendation_System/Health_policy_details.pdf"  # Update with actual PDF path
    healthcare_policy_agent(pdf_path)
