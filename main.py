import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


client = OpenAI(
    api_key=os.environ.get("API_key"),
    base_url="https://api.groq.com/openai/v1",
)

def ask_ai(question):
    response = client.responses.create(
    input=question,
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
        print(res)
    


