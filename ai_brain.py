from dotenv import load_dotenv
from groq import Groq
import os
import json

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_scholarship_data(text):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""
Extract the following fields:

- scholarship_name
- eligibility_criteria
- deadline
- award_amount
- application_link

Return ONLY valid JSON.

Do not use markdown.
Do not use code fences.
Do not explain anything.
Do not include any text before or after the JSON.

Scholarship Text:

{text}
"""
            }
        ]
    )

    data = json.loads(response.choices[0].message.content)

    return data
