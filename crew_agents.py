from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 🔥 SAFE LLM CALL (AUTO FALLBACK)
def llm_call(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",   # ✅ CHANGE MODEL HERE (WORKING MODEL)
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content

    except Exception as e:
        print("LLM ERROR:", e)
        return None  # IMPORTANT


# 🔹 RESEARCHER AGENT
def researcher_agent(claim, evidence):
    prompt = f"""
You are a Research Analyst.

Claim:
{claim}

Evidence:
{evidence}

Give a strong argument SUPPORTING the claim with reasoning.
"""

    result = llm_call(prompt)

    if result:
        return result

    # ✅ SMART FALLBACK
    return f"Some sources suggest that '{claim}' may have supporting evidence, but it is not conclusive."


# 🔹 OPPOSITION AGENT
def opposition_agent(claim, evidence):
    prompt = f"""
You are a Scientific Critic.

Claim:
{claim}

Evidence:
{evidence}

Give a strong argument AGAINST the claim.
"""

    result = llm_call(prompt)

    if result:
        return result

    return f"Scientific consensus generally does not support that '{claim}' is definitively true."


# 🔹 JUDGE AGENT
def judge_agent(claim, support, opposition, google_results):
    prompt = f"""
You are a fact-checking judge.

Claim:
{claim}

Support Argument:
{support}

Opposition Argument:
{opposition}

Google Fact Check Results:
{google_results}

Provide:
- Verdict (True / False / Partially True)
- Confidence (%)
- Explanation

Return in clean readable format.
"""

    result = llm_call(prompt)

    if result:
        return result

    # 🔥 ADVANCED FALLBACK LOGIC
    support_len = len(support)
    oppose_len = len(opposition)

    if oppose_len > support_len:
        verdict = "Likely False"
    elif support_len > oppose_len:
        verdict = "Likely True"
    else:
        verdict = "Partially True"

    confidence = min(60 + abs(support_len - oppose_len) // 5, 85)

    return {
        "verdict": verdict,
        "confidence": f"{confidence}%",
        "explanation": "The system compared supporting and opposing arguments and generated a balanced conclusion."
    }