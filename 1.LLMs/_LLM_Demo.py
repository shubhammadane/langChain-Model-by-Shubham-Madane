from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

response = llm.invoke("What is the capital of Maharashtra?")

print(response.content)