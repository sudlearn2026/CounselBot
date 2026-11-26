import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_sql_answer(question: str, records: list[dict]) -> str:

    if not records:
        return "No matching records were found for your question."

    records_json = json.dumps(
        records,
        indent=2,
        default=str
    )

    prompt = f"""
You are CounselBot, an AI assistant for Veridian Legal Hub.

Answer the user's question using only the SQL database
records provided below.

USER QUESTION:
{question}

DATABASE RESULTS:
{records_json}

INSTRUCTIONS:
1. Answer clearly and professionally.
2. Use only information present in the database results.
3. Do not invent facts or assume missing information.
4. Include relevant amounts, dates, statuses and names.
5. Format financial amounts in Indian numbering style where possible.
6. If multiple records are returned, summarize the important findings.
7. Mention the number of records returned when relevant.
8. Do not expose information that is not present in the results.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a factual legal database assistant. "
                    "Never fabricate database information."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()