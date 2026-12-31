from dotenv import load_dotenv
import os

load_dotenv()
name = os.getenv("GREETING_NAME")
print("你好，" + name)