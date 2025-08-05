
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool, RunContextWrapper
import rich
from dataclasses import dataclass # decorator

# uv add python-dotenv
# uv add openai-agents
# uv add chainlit
# chainlit run main.py -w

#--------------------------
load_dotenv()

#---------------class-----------
# data class banae hai agent ky liay jis main context pass kr sakhty
# context mean as a topic or subject jis main rehty huay  object bana rahy agent  q/a kary ga
#  data class m init khud chala daita banana ni parhta init ko
@dataclass
class user_info():
    name: str
    age: int
    address:str

#-----------------------
    
user_information = user_info("sania",38, "lalokhet" )

#--------------------------
@function_tool
async def fetch_usre_info(wrapper:RunContextWrapper[user_info]) -> str:
        # database sy mangwaya
        # list ko store kiya
        # list ki filter
        # if condition based on our context logic
        return f"user name is {wrapper.context.name} and user age is {wrapper.context.age} and the address is {wrapper.context.address}" 

#-----------------------
# agent ko class name diya hai apna square bracket main
# instance >> context >> wrapper ky pass
agent = Agent[user_info](
     model="gpt-4.1-nano",
     name="my_agent",
     instructions="you are a helpful assistant.",
     tools=[fetch_usre_info],
  )


   #---------------------------------
   #runner ko context main instance dy gay jo object m name ,age,address rakhta hai to runner responsible hai abh
   # context ko use karnay tool banana hota


res = Runner.run_sync(agent, "what is the name, age and address of the user?", context=user_information)
rich.print(res)
rich.print(res.final_output)