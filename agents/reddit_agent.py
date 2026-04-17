from tools.apify_tool import search_reddit
from tools.llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


PAIN_QUERIES = [
    "prediction market losing money tips",
    "how to predict sports outcomes reddit",
    "crowd wisdom trading signals problems",
    "prediction market not profitable",
    "sports betting prediction accuracy issues",
]

def reddit_agent():
    model = llm()

   
    all_posts = []
    seen_urls = set()
    for query in PAIN_QUERIES:
        posts = search_reddit(query)
        for post in posts:
            if post["url"] not in seen_urls:
                seen_urls.add(post["url"])
                all_posts.append(post)

    combined = "\n\n---\n\n".join(
        [f"POST {i+1}:\n{p['text']}" for i, p in enumerate(all_posts)]
    )

    
    pain_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a market research analyst.

Read these Reddit posts and extract the core user pain points related to:
- Difficulty predicting market/sports outcomes
- Losing money due to bad signals or predictions
- Lack of reliable crowd-sourced trading intelligence
- Frustration with existing prediction tools

Return a clean bullet list of pain points. Be specific, quote or paraphrase real frustrations."""),
        ("user", "Reddit posts:\n\n{combined}")
    ])

    pain_chain = pain_prompt | model | StrOutputParser()
    pain_summary = pain_chain.invoke({"combined": combined})

  
    filter_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are filtering Reddit posts for relevance.

From the posts below, identify which ones describe a PROBLEM that a crowd-wisdom trading/prediction platform could solve.
Return ONLY the POST numbers (e.g. "1, 3, 5") of relevant posts. Nothing else."""),
        ("user", "Posts:\n\n{combined}")
    ])

    filter_chain = filter_prompt | model | StrOutputParser()
    relevant_str = filter_chain.invoke({"combined": combined})

   
    relevant_indices = []
    for part in relevant_str.replace(" ", "").split(","):
        try:
            idx = int(part.strip()) - 1
            if 0 <= idx < len(all_posts):
                relevant_indices.append(idx)
        except ValueError:
            continue

    relevant_posts = [all_posts[i] for i in relevant_indices] if relevant_indices else all_posts[:5]

    return pain_summary, relevant_posts
