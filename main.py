from dotenv import load_dotenv
#from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
#from langchain_tavily import TavilySearch
from pydantic import BaseModel,Field
from typing import List
import os
load_dotenv()
llm=ChatOpenAI(model="openai/gpt-oss-20b:free",
               api_key=os.getenv("OPENROUTER_API_KEY"),
               base_url="HTTPS://openrouter.ai/api/v1",
               temperature=0.3,)
@tool
def calculator(expression:str)->str:
    """ calculate given mathematical expression"""
    return str(eval(expression))
agent=create_agent(model=llm,tools=[calculator])
class MathAnswer(BaseModel):
    question:str=Field(description="user request")
    answer:str=Field(description="calculated answer")
response=agent.invoke(
    {
        "messages":[
            {
                "role":"user",
                "content":"what is the answer of 45*39"
            }
        ]
    }
)
final_text=response["messages"][-1].content
print(final_text)
structured_model=llm.with_structured_output(MathAnswer)
result=structured_model.invoke(
    f""" question:what is the answer of 45*39
    aswer:{final_text}"""
)
print(result)
print(result.question)
print(result.answer)








def main():
    print("Hello from langchain-pydantic!")


if __name__ == "__main__":
    main()
