import os
from dotenv import load_dotenv
from openai import OpenAI

# Load your API key from environment variables
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

zero_shot_prompt = """Classify the sentiment of each review from 1 to 5, where:
1 = Very positive
2 = Positive
3 = Neutral
4 = Negative
5 = Very negative

Reviews:
1. Unbelievably good!
2. Shoes fell apart on the second use.
3. The shoes look nice, but they aren't very comfortable. 
4. Can't wait to show them off!
"""

zero_shot_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": zero_shot_prompt}],
    max_tokens=100
)
print("Zero-shot result:")
print(zero_shot_response.choices[0].message.content)
print("\n" + "="*50 + "\n")

#