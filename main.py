import os
from langchain.chat_models import init_chat_model

# api_key = os.getenv("OPENAI_API_KEY")
model = init_chat_model(
    model="llama3.2",
    model_provider="openai",
    temperature=0,
    # api_key="",
    base_url="http://localhost:11434/v1"
)
response = model.invoke("You are a helpful assistant who gives succinct answers. What is the largest airport in Illinois?")
print(response.content)