import os 
from dotenv import load_dotenv  
from openai import OpenAI

#One-shot prompting
one_shot_prompt = """Classify sentiment as 1-5 (negative to positive):
Example:
Love these! = 5

Reviews:
1. Unbelievably good! = 
2. Shoes fell apart on the second use. = 
3. The shoes look nice, but they aren't very comfortable. = 
4. Can't wait to show them off! =
"""

one_shot_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": one_shot_prompt}],
    max_tokens=100
)
print("One-shot result:")
print(one_shot_response.choices[0].message.content)
print("\n" + "="*50 + "\n")

# Multi-example prompting
multi_example_prompt = """Classify sentiment as 1-5 (negative to positive):
1. Comfortable, but not very pretty = 2
2. Love these! = 5
3. Unbelievably good! = 
4. Shoes fell apart on the second use. = 
5. The shoes look nice, but they aren't very comfortable. = 
6. Can't wait to show them off! = 
"""

multi_example_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": multi_example_prompt}],
    max_tokens=100
)
print("Multi-example result:")
print(multi_example_response.choices[0].message.content)