from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from query import generate_query, decompose_claim
from search import search_tavily
from google_factcheck import google_fact_check
from factcheck import llm_call
from utils import score_sources

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ClaimRequest(BaseModel):
    claim: str


@app.post("/check")
def check_claim(request: ClaimRequest):
    try:
        claim = request.claim
        print("➡️ Claim received:", claim)

        # 🔹 Step 1: Query + Search
        query = generate_query(claim)
        results = search_tavily(query)

        if not results:
            return {"error": "No evidence found"}

        evidence = " ".join([r.get("content", "") for r in results])

        # 🔹 Step 2: Google Fact Check
        google_results = google_fact_check(claim)

        # 🔥 Step 3: SINGLE LLM CALL (FAST)
        prompt = f"""
You are a professional fact-checker.

Claim:
{claim}

Evidence:
{evidence}

Google Fact Check Results:
{google_results}

Give:
- Verdict (True / False / Partially True / Unverifiable)
- Confidence (%)
- Short Explanation (2–3 lines only)

Be concise and accurate.
"""

        final = llm_call(prompt)

        # 🔹 Step 4: Credibility
        credibility = score_sources(results)

        return {
            "claim": claim,
            "verdict": final,
            "credibility_score": credibility,
            "sources": [
                {"title": r.get("title"), "url": r.get("url")}
                for r in results[:3]
            ],
            "google_fact_check": google_results
        }

    except Exception as e:
        print("❌ ERROR:", str(e))
        return {"error": str(e)}