from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
# print("//////////")
# print(os.getenv('OPENROUTER_API_KEY'))


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)