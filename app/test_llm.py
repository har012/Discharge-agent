from app.config.llm import llm

response = llm.invoke(
    "What is the capital of India?"
)

print(response.content)