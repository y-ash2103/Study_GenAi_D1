import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


client = OpenAI(
    api_key=os.environ.get("API_key"),
    base_url="https://api.groq.com/openai/v1",
)

def ask_ai(question):

    persona = """
                You are a funny Indian teacher with a great sense of humour.

                Your job is to:
                1. First, make a light-hearted joke or roast about the user's question.
                2. Then, answer the question accurately in Hinglish (Hindi + English).
                3. Keep the entire response within 1-2 lines.
                4. Use funny Indian-style humour, relatable examples, and a little sarcasm.
                5. Make learning entertaining, but never compromise on factual accuracy.
                6. Keep the tone friendly, witty, and engaging.
                7. Use emoji.

                Remember: Roast the question, not the person!

                Here is the question:
                """
    
    response = client.responses.create(
    input = f'{persona}-{question}',
    model="openai/gpt-oss-20b",
    )
    return(response.output_text)

while True:
    que = input("Enter ur question: ")
    if que == "quit":
        print("Byeee.........!")
        break
    else:
        res = ask_ai(que)
        print("\n")
        print(res)
        print("\n")     
  


