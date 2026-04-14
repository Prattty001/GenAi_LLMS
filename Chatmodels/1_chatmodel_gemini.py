from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# result = model.invoke("What is the capital of India?")
result = model.invoke("Suggest me 5 indian female names?",temperature=0)

print(result.content)