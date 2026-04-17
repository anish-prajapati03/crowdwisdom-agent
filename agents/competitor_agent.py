from tools.llm import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def competitor_agent(research_data: str) -> str:
    model = llm()

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a competitive intelligence analyst.

Using the product research provided, create a detailed competitive analysis report in this format:

## Competitive Analysis Report

### 1. Identified Competitors
List each competitor with a one-line description.

### 2. Comparison Table
Create a markdown table comparing CrowdWisdom vs each competitor across:
| Feature | CrowdWisdom | Competitor A | Competitor B | ... |
Include: Crowd-sourced signals, AI predictions, Ease of use, Pricing model, Target audience

### 3. CrowdWisdom Strengths
- <strength>

### 4. CrowdWisdom Weaknesses
- <weakness>

### 5. Unique Competitive Advantage
<1-2 sentence summary of what makes CrowdWisdom distinctly different>

### 6. Market Opportunity
<Where competitors fall short and CrowdWisdom can win>

Be analytical and specific."""),
        ("user", "Product research:\n\n{research_data}")
    ])

    chain = prompt | model | StrOutputParser()
    return chain.invoke({"research_data": research_data})
