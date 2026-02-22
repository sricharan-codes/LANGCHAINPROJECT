from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import  ChatPromptTemplate

model = OllamaLLM(model="llama3.2")
template = """
you are a helpful assistant. Answer the following question:
{question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model
while True:
    print("\n\n")
    question = input("Enter your question (or 'exit' to quit): ")
    print("\n\n")
    if question.lower() == "exit":
        break
    response = chain.invoke({"question": question}) 
    print(response)
