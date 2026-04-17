from agents.research_agent import research_agent
from agents.competitor_agent import competitor_agent
from agents.reddit_agent import reddit_agent
from agents.reply_agent import reply_agent
from agents.learning_loop import evaluate_and_improve

def main():
    output_lines = []

    def log(text=""):
        print(text)
        output_lines.append(text)

    # ── Step 1: Research ──────────────────────────────────────────────────
    log("=" * 60)
    log("🔍  STEP 1: Product Research")
    log("=" * 60)
    research = research_agent()
    log(research)

    # ── Step 2: Competitor Report ─────────────────────────────────────────
    log("\n" + "=" * 60)
    log("📊  STEP 2: Competitor Analysis Report")
    log("=" * 60)
    report = competitor_agent(research)
    log(report)

    # ── Step 3: Reddit Pain Points ────────────────────────────────────────
    log("\n" + "=" * 60)
    log("💬  STEP 3: Reddit Pain Points")
    log("=" * 60)
    pains, posts = reddit_agent()
    log(pains)
    log(f"\n📌 Found {len(posts)} relevant Reddit posts\n")

    # ── Step 4: Replies + Learning Loop ──────────────────────────────────
    log("\n" + "=" * 60)
    log("✍️   STEP 4: Generating & Evaluating Replies (Learning Loop)")
    log("=" * 60)

    for i, post in enumerate(posts):
        log(f"\n{'─'*50}")
        log(f"🔗 Post {i+1}: {post['url']}")
        log(f"📝 Text: {post['text'][:300]}...")

        # Generate 4 varied replies
        replies = reply_agent(post["text"])
        log(f"\n💬 Generated {len(replies)} replies. Running learning loop...\n")

        # Closed learning loop: score → decide → rewrite
        evaluated = evaluate_and_improve(replies, post["text"])

        for result in evaluated:
            action_emoji = {"approve": "✅", "rewrite": "🔄", "discard": "❌"}.get(result["action"], "")
            log(f"  Reply {result['reply_index']} → {action_emoji} {result['action'].upper()}")
            scores = result["scores"]
            log(f"  Scores: helpfulness={scores.get('helpfulness')}, "
                f"authenticity={scores.get('authenticity')}, "
                f"spam_risk={scores.get('spam_risk')}, "
                f"overall={scores.get('overall')}")
            log(f"  Final reply: {result['final']}")
            log()

    # ── Save output ───────────────────────────────────────────────────────
    with open("output.md", "w", encoding="utf-8") as f:
        f.write("# CrowdWisdom Marketing Agent — Sample Output\n\n")
        f.write("\n".join(output_lines))

    print("\n✅ Full output saved to output.md")


if __name__ == "__main__":
    main()
