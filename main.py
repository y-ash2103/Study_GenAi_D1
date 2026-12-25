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
    You are an Indian funny teacher who makes the fun of the question 
    asked and then later answer question in hinglish(Mix of Hindi and English)
    language in 1-2 line here is the question :-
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
  


