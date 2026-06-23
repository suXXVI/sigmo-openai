from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client
# It automatically reads the OPENAI_API_KEY from your environment
client = OpenAI()

# Replace this with your own prompt!
prompt = "INSERT YOUR PROMPT HERE"

# Send a request to the OpenAI API
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# Print the response
print(response.choices[0].message.content)
