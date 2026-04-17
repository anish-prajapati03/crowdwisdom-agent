# CrowdWisdom Marketing Agent

An autonomous multi-agent AI pipeline that researches [CrowdWisdom Trading](https://www.crowdwisdomtrading.com/), analyzes competitors, finds Reddit users experiencing the pain points the product solves, generates human-sounding replies, and self-improves them via a closed learning loop.

---

## Architecture

```
main.py
  │
  ├── 1. research_agent      → Scrapes crowdwisdomtrading.com → structured product profile
  ├── 2. competitor_agent    → Builds competitive analysis report + comparison table
  ├── 3. reddit_agent        → Searches 5 pain-point queries → filters relevant posts
  └── 4. For each post:
            ├── reply_agent          → Generates 4 varied, human-sounding replies
            └── evaluate_and_improve → Closed learning loop (score → decide → rewrite)
```

### Closed Learning Loop (Hermes-style Tool Calling)

Uses Mistral's built-in function calling via LangChain `@tool`:

```
Reply
  │
  ▼
score_reply()      → scores: helpfulness, authenticity, spam_risk, relevance, overall (1–10)
  │
  ▼
decide_action()    → "approve" / "rewrite" / "discard"
  │
  ├── approve  → Final reply ✅
  ├── rewrite  → rewrite_reply() → re-score → Final reply 🔄
  └── discard  → Dropped ❌
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| [Mistral AI](https://mistral.ai) (`mistral-small-2506`) | LLM for all agents + tool calling |
| [LangChain](https://langchain.com) | Agent chains, prompt templates, tool decorators |
| [Apify](https://apify.com) | Web scraping (website + Reddit) |
| `python-dotenv` | Environment variable management |

---

## Project Structure

```
CrowdWisdom_Agent/
├── agents/
│   ├── research_agent.py      # Scrapes & profiles the product
│   ├── competitor_agent.py    # Competitive analysis report
│   ├── reddit_agent.py        # Finds pain-point Reddit posts
│   ├── reply_agent.py         # Generates 4 varied replies per post
│   └── learning_loop.py       # Closed loop: score → decide → rewrite
├── tools/
│   ├── llm.py                 # Mistral LLM factory
│   └── apify_tool.py          # Apify scraping tools
├── main.py                    # Pipeline orchestrator
├── output.md                  # Sample output (auto-generated)
├── SUBMISSION.md              # Submission document
├── .env.example               # Environment variable template
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd CrowdWisdom_Agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
```bash
cp .env.example .env
```
Edit `.env` and fill in your keys:
```
MISTRAL_API_KEY=your_mistral_api_key
APIFY_API_TOKEN=your_apify_token
```

### 4. Run
```bash
python main.py
```

Output is printed to console and saved to `output.md`.

---

## Sample Output

See [`SUBMISSION.md`](./SUBMISSION.md) for full sample output including 5 Reddit replies with direct post links.

---

## Deliverables

- [x] Python code with working solution
- [x] Closed learning loop using Mistral tool calling (Hermes-style)
- [x] 5 Reddit reply examples with direct post links
- [x] APIFY token documented in submission
- [x] Competitor analysis report with comparison table
