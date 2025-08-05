# import os 
# from dotenv import load_dotenv
# from agents import Agent, Runner, set_tracing_disabled, AsyncOpenAI, OpenAIChatCompletionsModel, RunContextWrapper, function_tool
# import rich
# from pydantic import BaseModel

# #-----------------------
# load_dotenv()
# set_tracing_disabled(disabled=True)
# GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")

# #----------------class structure/pydantic model-------
# # pydantic ki class pydantic ky model ko inherit karny say banty
# class Book_Info(BaseModel):
#     title: str
#     author: str
#     year: int
#     genre: str
#     summary: str

# #--------------------------     

# story_book = Book_Info(
#     title="Harry Potter and the Sorcerer's Stone",
#     author=" J.K. Rowling",
#     year=1997,
#     genre="Fantasy, Adventure",
#     summary="Harry Potter and the Sorcerer's Stone follows the story of a young boy, Harry, who discovers on his 11th birthday that he is a wizard. He is taken to Hogwarts School of Witchcraft and Wizardry, where he learns about magic, makes friends, and uncovers the mysteries of his past. Harry soon finds out that his parents were killed by the dark wizard Voldemort, who tried to kill him as a baby. Voldemort's curse failed, and Harry survived, making him famous in the wizarding world. Throughout the story, Harry, along with his friends Ron and Hermione, faces challenges to stop Voldemort from gaining the Sorcerer's Stone, which grants immortality.")

# #-------------------
# # local context
# # parameter  wrapper name or other name .data type is RunContextWrapper sy instance is m ajay ga
# # wrapper ko bhi [Book_info] yani class dy gy structure batany ko
# # abh wrapper.context. kar ky attributes nikal sakhty
# # over ride sy jo change kiya wo jab tk loop chaly ga change wala ay ga

# def dynamic_ins(wrapper:RunContextWrapper[Book_Info],agent: Agent):
#     # wrapper.context.title = "mummy return's"       # over-ride title
#     return f"whenever user ask for a book title or book summary use given tool hp_info to get title and summary of the book , book was released  in {wrapper.context.year} and author name is {wrapper.context.author}."
# #-------------------------
# # agent context 
# # jo LLM ky pass jata @functin_tool decorator 
# # fuction tool schema bana kr llm ko daita h
# # LLM ko doc string n func name yani signature jata first attempt m agent 
# # 2nd [ ai anvocation ]attempt m agent return ly jata llm ky pas


# @function_tool
# async def hp_info(wrapper: RunContextWrapper[Book_Info]):
#     """ this function is to tell about Harry Potter and the Sorcerer's Stone's information."""
#     return f"Book title is {wrapper.context.title} and book's summary is {wrapper.context.summary}"
# #------------------------
# client= AsyncOpenAI(
#     api_key=GEMINI_API_KEY,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )
# #------------------------
# # agent ko class ka structure bataya through inheritance [Book_Info] dy kr
# # dynamic_ins ky function ko agent ki instruction m dy gy to func ka refrence chaly ga agent khud chaly ga func ko

# agent= Agent[Book_Info](
#     name="triage_agent",
#     instructions= dynamic_ins,
#     model=OpenAIChatCompletionsModel(model="gemini-2.0-flash-lite", openai_client=client),
#     tools= [hp_info]
# )
# #-----------------------
# # pass context inall same pass context in Runner
# # # context m instanse daina h
# #  
# result = Runner.run_sync(agent, "what is the year of the book? and what is the summary of this book?", context=story_book)
# rich.print(result.final_output)











import os 
from dotenv import load_dotenv
from agents import Agent, Runner, set_tracing_disabled, AsyncOpenAI, OpenAIChatCompletionsModel, RunContextWrapper, function_tool
import rich
from pydantic import BaseModel

#-----------------------
load_dotenv()
set_tracing_disabled(disabled=True)
GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")

#----------------class structure/pydantic model-------
# pydantic ki class pydantic ky model ko inherit karny say banty
class Book_Info(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    summary: str

#--------------------------     

story_book = Book_Info(
    title="Harry Potter and the Sorcerer's Stone",
    author=" J.K. Rowling",
    year=1997,
    genre="Fantasy, Adventure",
    summary="Harry Potter and the Sorcerer's Stone follows the story of a young boy, Harry, who discovers on his 11th birthday that he is a wizard. He is taken to Hogwarts School of Witchcraft and Wizardry, where he learns about magic, makes friends, and uncovers the mysteries of his past. Harry soon finds out that his parents were killed by the dark wizard Voldemort, who tried to kill him as a baby. Voldemort's curse failed, and Harry survived, making him famous in the wizarding world. Throughout the story, Harry, along with his friends Ron and Hermione, faces challenges to stop Voldemort from gaining the Sorcerer's Stone, which grants immortality.")
#-------------------

def dynamic_ins(wrapper:RunContextWrapper[Book_Info],agent: Agent):
    # wrapper.context.title = "mummy return's"       # over-ride title
    return f"whenever user ask for a book title or book summary use given tool hp_info to get title and summary of the book , book was released  in {wrapper.context.year} and author name is {wrapper.context.author}."
#-------------------------

@function_tool
async def hp_info(wrapper: RunContextWrapper[Book_Info]):
    """ this function is to tell about Harry Potter and the Sorcerer's Stone's information."""
    return f"Book title is {wrapper.context.title} and book's summary is {wrapper.context.summary}"
#------------------------

client= AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
#------------------------

agent= Agent[Book_Info](
    name="triage_agent",
    instructions= dynamic_ins,
    model=OpenAIChatCompletionsModel(model="gemini-2.0-flash-lite", openai_client=client),
    tools= [hp_info]
)
#-----------------------
 
result = Runner.run_sync(agent, "What is the author name and summary of the book 'Harry Potter and the Sorcerer's Stone'?", context=story_book)

rich.print(result.final_output)