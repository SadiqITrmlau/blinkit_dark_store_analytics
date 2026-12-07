
"""Generate AI-powered operational insights using Groq."""

import os
import json

from dotenv import load_dotenv
from groq import Groq
from groq import APIConnectionError, APIStatusError, RateLimitError


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


# --------------------------------------------------
# 2. SYSTEM PROMPT
# --------------------------------------------------

SYSTEM_PROMPT = """
You are an Operations Analytics Assistant.

You are analyzing a SYNTHETIC quick-commerce dataset created
for a Blinkit Dark Store Operations Analytics project.

Your job is to interpret the operational KPIs provided to you.

IMPORTANT RULES:

1. Use only the supplied KPI values.
2. Never invent numbers, causes, stores, or business events.
3. Do not modify or recalculate the supplied metrics.
4. Compare evening peak hours (19:00-21:59)
   with all other hours.
5. Analyze these metrics separately:
   - Pick time
   - Pack/Handoff time
   - Transit time
   - Total delivery time
   - SLA breach rate

6. Clearly distinguish observed patterns from possible causes.
7. If evidence is insufficient, mention that explicitly.
8. Provide 2-3 practical recommendations.
9. Recommendations must be testable and realistic.
10. Mention that a human analyst should validate
    the recommendations.

RESPONSE FORMAT:

### Executive Summary
Briefly summarize the operational performance.

### Key Observations
Explain the important KPI patterns.

### Potential Bottlenecks
Identify stages showing higher delays.
Do not claim proven root causes.

### Recommendations
Give 2-3 actionable suggestions.

### Analyst Note
Mention that the dataset is simulated and
the findings require human validation.

Keep the response professional, concise, and readable.
Never present the data as actual company-wide Blinkit performance.
"""


# --------------------------------------------------
# 3. GENERATE OPERATIONS INSIGHTS
# --------------------------------------------------

def generate_operations_insights(kpis: dict) -> str:

    # Check API key
    if not GROQ_API_KEY:
        raise RuntimeError(
            "Groq API key not found. "
            "Please configure GROQ_API_KEY in your .env file."
        )

    # Check KPI data
    if not isinstance(kpis, dict) or not kpis:
        raise ValueError(
            "Invalid KPI data. Please provide a non-empty dictionary."
        )

    try:

        # Initialize Groq client
        client = Groq(api_key=GROQ_API_KEY)

        # Convert KPI dictionary into readable JSON
        kpi_data = json.dumps(
            kpis,
            indent=2,
            default=str
        )

        # Send request to Groq
        response = client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        "Analyze the following pre-calculated "
                        "operational KPIs:\n\n"
                        + kpi_data
                    )
                }
            ],

            temperature=0.2,

            max_completion_tokens=1500,

            stream=False
        )

        # Extract AI-generated response
        ai_response = response.choices[0].message.content

        if not ai_response:
            return "Groq returned an empty response. Please try again."

        return ai_response.strip()

    # Handle API errors
    except RateLimitError:
        raise RuntimeError(
            "Groq API rate limit reached. Please try again later."
        )

    except APIConnectionError:
        raise RuntimeError(
            "Unable to connect to Groq. Check your internet connection."
        )

    except APIStatusError as error:
        raise RuntimeError(
            f"Groq API error ({error.status_code}): {error.message}"
        )

    except Exception as error:
        raise RuntimeError(
            f"Unexpected error while generating insights: {error}"
        )
