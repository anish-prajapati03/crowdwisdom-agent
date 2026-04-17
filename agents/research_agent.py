from tools.apify_tool import scrape_website
from tools.llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

PRODUCT_URL = "https://www.crowdwisdomtrading.com/"

def research_agent():
    model = llm()
    content = scrape_website(PRODUCT_URL)

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a product intelligence analyst.

Given website content, extract and return a structured profile in this exact format:

## Product Name
<name>

## What It Does (1-2 sentences)
<description>

## Core Features
- <feature 1>
- <feature 2>
...

## Target Users
- <user type 1>
- <user type 2>
...

## Problems It Solves
- <problem 1>
- <problem 2>
...

## Known or Likely Competitors
- <competitor 1>
- <competitor 2>
...

Be specific and factual. Only use information from the content provided."""),
        ("user", "Website content:\n\n{content}")
    ])

    chain = prompt | model | StrOutputParser()
    return chain.invoke({"content": content})
