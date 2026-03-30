import google.generativeai as genai
import os
from dotenv import load_dotenv

# ✅ Load env properly
load_dotenv(dotenv_path=".env")

api_key = os.getenv("GEMINI_API_KEY")

print("GEMINI KEY:", api_key[:10] if api_key else "NONE")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY missing")

# ✅ Configure Gemini
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


# 🔥 LLM CALL
def llm_call(prompt):
    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.3,
            }
        )

        return response.text

    except Exception as e:
        print("❌ GEMINI ERROR:", str(e))
        return None

# 🔹 RESEARCHER
def researcher_agent(claim, evidence):
    prompt = f"""
You are a Research Analyst.

Claim:
{claim}

Evidence:
{evidence}

Give a strong argument SUPPORTING the claim.
"""

    result = llm_call(prompt)
    return result if result else "⚠️ Failed to generate support argument."


# 🔹 OPPOSITION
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
    return result if result else "⚠️ Failed to generate opposition argument."


# 🔹 JUDGE (NO FAKE LOGIC)
def judge_agent(claim, support, opposition, google_results):
    prompt = f"""
You are a professional fact-checking judge.

Claim:
{claim}

Support Argument:
{support}

Opposition Argument:
{opposition}

Google Fact Check Results:
{google_results}

Return:
- Verdict (True / False / Partially True / Unverifiable)
- Confidence (%)
- Explanation
- Key Sources
"""

    result = llm_call(prompt)
    return result if result else "⚠️ Failed to generate verdict."