"""
file: llm.py
establishes the llm

"""

# 1. Correct import for LangChain's Azure OpenAI integration
from langchain_openai  import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

import os
from dotenv import load_dotenv

load_dotenv()

# 2. Initialize the Azure model using your environment variables
azure_model = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    temperature=0,
)


def llm_explain(prompt:str)-> str:
    messages = [
    SystemMessage(content="You are a helpful assistant that answers clearly and concisely."),
    HumanMessage(content=prompt)
    ]
    return azure_model.invoke(messages)



if __name__=="__main__":
    prompt = "What are my rights as consumer"
    result = llm_explain(prompt)
    print (result.text)