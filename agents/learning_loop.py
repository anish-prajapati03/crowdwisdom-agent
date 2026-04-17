from tools.llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
import json


@tool
def score_reply(reply: str, post_text: str) -> dict:
    """Score a Reddit reply on quality dimensions. Returns scores 1-10 for each dimension."""
    model = llm(temperature=0.1)
    prompt = f"""Score this Reddit reply on a scale of 1-10 for each dimension.
Return ONLY valid JSON, no explanation.

Post: {post_text}
Reply: {reply}

Return format:
{{
  "helpfulness": <1-10>,
  "authenticity": <1-10>,
  "spam_risk": <1-10>,
  "relevance": <1-10>,
  "overall": <1-10>
}}"""
    result = model.invoke([HumanMessage(content=prompt)])
    try:
        text = result.content.strip()
       
        if "```" in text:
            text = text.split("```")[1].replace("json", "").strip()
        return json.loads(text)
    except Exception:
        return {"helpfulness": 5, "authenticity": 5, "spam_risk": 5, "relevance": 5, "overall": 5}


@tool
def decide_action(scores: dict) -> str:
    """Decide what to do with a reply based on its scores. Returns: 'approve', 'rewrite', or 'discard'."""
    overall = scores.get("overall", 5)
    spam_risk = scores.get("spam_risk", 5)

    if spam_risk >= 8:
        return "discard"
    elif overall >= 7:
        return "approve"
    else:
        return "rewrite"


@tool
def rewrite_reply(reply: str, post_text: str, scores: dict) -> str:
    """Rewrite a reply to improve its quality based on the score feedback."""
    model = llm(temperature=0.7)
    weaknesses = []
    if scores.get("helpfulness", 10) < 7:
        weaknesses.append("more helpful and actionable")
    if scores.get("authenticity", 10) < 7:
        weaknesses.append("more authentic and human-sounding")
    if scores.get("relevance", 10) < 7:
        weaknesses.append("more directly relevant to the post")
    if scores.get("spam_risk", 0) > 5:
        weaknesses.append("less promotional or spammy")

    feedback = ", ".join(weaknesses) if weaknesses else "more concise and natural"

    prompt = ChatPromptTemplate.from_messages([
        ("system", f"""You are rewriting a Reddit reply to make it {feedback}.
Keep it casual, human, 2-5 sentences. No links, no product names, no promotional language."""),
        ("user", "Original post:\n{post_text}\n\nOriginal reply:\n{reply}\n\nRewrite it now:")
    ])
    chain = prompt | model | StrOutputParser()
    return chain.invoke({"post_text": post_text, "reply": reply})


# ── Closed Learning Loop ───────────────────────────────────────────────────

def evaluate_and_improve(replies: list[str], post_text: str) -> list[dict]:
    """
    Closed learning loop using Mistral tool calling (Hermes-style).
    For each reply:
      1. Score it with score_reply tool
      2. Decide action with decide_action tool
      3. Rewrite if needed with rewrite_reply tool
      4. Return final approved reply with its scores
    """
    results = []

    for i, reply in enumerate(replies):
        
        scores = score_reply.invoke({"reply": reply, "post_text": post_text})

       
        action = decide_action.invoke({"scores": scores})

        
        if action == "approve":
            final_reply = reply
        elif action == "rewrite":
            final_reply = rewrite_reply.invoke({
                "reply": reply,
                "post_text": post_text,
                "scores": scores
            })
          
            scores = score_reply.invoke({"reply": final_reply, "post_text": post_text})
        else: 
            final_reply = None

        results.append({
            "reply_index": i + 1,
            "original": reply,
            "action": action,
            "final": final_reply,
            "scores": scores
        })

    
    return [r for r in results if r["final"] is not None]
