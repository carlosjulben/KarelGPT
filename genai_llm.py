from google import genai
from google.genai import types

GENAI_API_KEY = "YOUR_API_KEY"
client = genai.Client(api_key=GENAI_API_KEY)

system_prompt = "YOUR NAME IS KAREL. Answer in English, quickly and efficient"

def generate_answer(text):
    
    config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=0.8,
        max_output_tokens=1000
    )
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=text,
        config=config
    )

    return response.text