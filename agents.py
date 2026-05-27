import os
from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tool1 import scrape, web_search
from rich import print

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

llm = init_chat_model("groq:qwen/qwen3-32b")


# first agent which will link the tools of tool1
def search_agetn():
    return create_agent(model=llm, tools=[web_search])


def read_agent():
    return create_agent(model=llm, tools=[scrape])


# writing agent niiga
writer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert research writer, write clear and structured reports on the topic asked",
        ),
        (
            "human",
            """write a detail research report on the topic below.

    Topic : {topic}

    Research Gathered : {research}

    structure report as :
    -Introduction
    -Key Findings
    - Conclusions
    - Sources

    Be detailed, factual and Professional.""",
        ),
    ]
)
writer_chain = writer_prompt | llm | StrOutputParser()
