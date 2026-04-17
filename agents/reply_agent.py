from tools.llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def reply_agent(post_text: str, product_context: str = "") -> list[str]:
    model = llm(temperature=0.8) 

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a genuine Reddit community member who has experience with trading and prediction markets.

You want to help people who are struggling with the problems described in their posts.

Generate exactly 4 different replies to the Reddit post. Each reply must:
- Sound like a real human wrote it (casual, conversational Reddit tone)
- Directly address the specific pain point in the post
- Be genuinely helpful — share insight, experience, or a tip
- Vary in style: one empathetic, one analytical, one story-based, one practical tip
- Be 2-5 sentences max
- NOT include any links, product names, or promotional language
- NOT start with "I" in every reply (vary the opening)
- NOT sound like a bot or customer service agent

Format your response as:
REPLY 1:
<reply>

REPLY 2:
<reply>

REPLY 3:
<reply>

REPLY 4:
<reply>"""),
        ("user", "Reddit post:\n\n{post_text}")
    ])

    chain = prompt | model | StrOutputParser()
    raw = chain.invoke({"post_text": post_text})

   
    replies = []
    for block in raw.split("\n\n"):
        block = block.strip()
        if block.upper().startswith("REPLY"):
            lines = block.split("\n", 1)
            if len(lines) == 2:
                replies.append(lines[1].strip())

    
    return replies if replies else [raw]
