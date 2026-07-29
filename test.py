import os
from dotenv import load_dotenv

load_dotenv()

print("API Key:", os.getenv("GEMINI_API_KEY"))
print("Secret Key:", os.getenv("SECRET_KEY"))