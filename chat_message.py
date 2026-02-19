import os
from dotenv import load_dotenv
from openai import OpenAI

#Load environment viriables from .env
load_dotenv()

#Get API key
api_key = os.getenv("OPENAI_API_KEY")

#Optional: check if key is loaded
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file.")

#Create OpenAI client
client = OpenAI(api_key=api_key)



message = [{"role": "user", "content": "You are a helpful math tutor hat speaks concisely."}]
user_msg = ["Explain what pi is.","Summarise this in two bullet points."]

#Loop over user questions
for q in user_msg:
    print("User:", q)

#Create a adictionary for the user message from q and append to messages
user_dict = {"role": "user", "content": q}
message.append(user_dict)

#Create a response for the user message
response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=message,
        max_completion_tokens=100
    )

#Append the assistant message to messages as a dictionary with role "assistant"
assistant_dict = {"role": "assistant", "content": response.choices[0].message.content}
message.append(assistant_dict)
print("Assistant: ",response.choices[0].message.content, "\n")