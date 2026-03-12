from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()

job_description = """
We are looking for an AI Generalist who can build RAG pipelines,
work with LangChain or LangGraph, write Python scripts, and deploy
small AI tools. Experience with prompt engineering required.
"""

my_skills = """
- Prompt engineering (done in fellowship)
- RAG pipelines (done in fellowship)
- MCP basics (done in fellowship)
- Python basics (shaky but present)
- Healthcare domain knowledge
- No LangGraph experience yet
- No deployment experience yet
"""

prompt = f"""
You are a career advisor for someone pivoting into AI roles in the US.

Here is a job description:
{job_description}

Here are my current skills:
{my_skills}

Give me:
1. Skills I already have that match this job
2. Skills I am missing
3. One specific thing I should build this week to close the biggest gap

Keep it short. Use bullet points.
"""

message = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": prompt}]
)

print(message.content[0].text)