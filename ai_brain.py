import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_scholarship_data(text):

    prompt = f"""
You are an AI assistant that extracts scholarship information from PDF text.

Extract the following fields:

- scholarship_name
- eligibility_criteria
- deadline
- award_amount
- application_link

Rules:
- Return ONLY valid JSON.
- Do NOT use markdown.
- Do NOT use code fences.
- Do NOT explain anything.
- Do NOT include any text before or after the JSON.
- If a field is missing, return null.
- Do NOT guess or hallucinate information.

Output format:

{{
    "scholarship_name": "",
    "eligibility_criteria": "",
    "deadline": "",
    "award_amount": "",
    "application_link": ""
}}

Scholarship Text:

{text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    try:
        data = json.loads(response.choices[0].message.content)

    except json.JSONDecodeError:

        print("\nInvalid JSON returned by Groq.\n")

        data = {
            "scholarship_name": None,
            "eligibility_criteria": None,
            "deadline": None,
            "award_amount": None,
            "application_link": None
        }

    return data