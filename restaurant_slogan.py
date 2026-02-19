
import os 
from dotenv import load_dotenvOpenAI
from openai import OpenAI, api_key


#Assign your API keapi_key = os.getenv("OPENAI_API_KEY")  # <-- replace with your real keyour real key

#Create the OpenAI client
client = OpenAI(api_key=api_key)

#Your prompt
prompt = """Give an eye-catching slogan for a restaurant with Italian, Chinese food and fine-dining, fast-food, etc."""

#Make the request to the Chat Completions endpoint
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    temperature=0
)

#Print the response
print(response.choices[0].message.content)
