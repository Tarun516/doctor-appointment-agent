import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

class LLMModel:
    def __init__(self,model_name = ""):
        if not model_name:
            raise ValueError("Model is not defined")

        self.model_name = model_name
        self.gemini_model = ChatGoogleGenerativeAI(model= self.model_name)
    
    def get_model(self):
        return self.gemini_model

if __name__ == "__main__":
    llm_instance = LLMModel()
    llm_model = llm_instance.get_model()
    response = llm_model.invoke("Yoo")

    print(response)
    
