from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

def get_response(prompt):
    response=client.chat.completions.create(
        messages=[
            {"role":"user",
             "content":prompt}
        ],
        model="llama-3.1-8b-instant"
    )

    return response.choices[0].message.content