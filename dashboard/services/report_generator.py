"""
Executive AI Report Generator
"""

import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class ReportGenerator:
    def __init__(
        self,
        api_key: str | None = None,
    ):

        resolved_api_key = api_key or os.getenv("GROQ_API_KEY")

        if not resolved_api_key:
            raise RuntimeError(
                "GROQ_API_KEY was not found. Add it to the project .env file."
            )

        self.client = Groq(
            api_key=resolved_api_key,
        )

    def generate_summary(
        self,
        summary,
        executive,
        revenue_at_risk,
        estimated_revenue_protected,
    ):
        """
        Generate portfolio-level AI strategic commentary.
        """

        high_risk_percentage = (summary["high_risk"] / summary["total_customers"]) * 100

        protected_percentage = (
            (estimated_revenue_protected / revenue_at_risk) * 100
            if revenue_at_risk > 0
            else 0
        )

        prompt = f"""
You are a Senior Customer Retention Strategy Advisor.

The dashboard already displays the portfolio metrics,
financial calculations, executive summary and operational
action plan.

Your role is to add strategic interpretation without
repeating the dashboard content.

Portfolio Evidence

Total Customers:
{summary["total_customers"]:,}

High-Risk Customers:
{summary["high_risk"]:,}

High-Risk Customer Percentage:
{high_risk_percentage:.1f}%

Medium-Risk Customers:
{summary["medium_risk"]:,}

Low-Risk Customers:
{summary["low_risk"]:,}

Average Churn Probability:
{summary["average_probability"]:.2%}

Revenue At Risk:
${revenue_at_risk:,.2f}

Estimated Revenue Protected:
${estimated_revenue_protected:,.2f}

Estimated Protection Rate:
{protected_percentage:.1f}%

Highest-Risk Contract Segment:
{executive["highest_contract"]}

Return exactly these three marked sections:

[STRATEGIC_INTERPRETATION]
Explain what the portfolio pattern means for senior
management.

Focus on the relationship between customer concentration,
churn exposure and targeted retention.

Reference the supplied evidence where useful, but do not
list every metric again.

[RISK_OUTLOOK]
Explain what management should monitor if the current
portfolio pattern continues.

Discuss only risks supported by the supplied churn results.
Do not invent market trends, regulatory risks, customer
sentiment, cybersecurity risks or external business factors.

[LEADERSHIP_CONSIDERATION]
Provide one concise leadership-level consideration.

Explain how management should allocate attention or
retention resources based on the supplied portfolio results.

Do not reproduce the existing action plan.

Rules:

- Use only the supplied portfolio evidence.
- Plain text only.
- Use the section markers exactly as written.
- Do not add extra headings.
- Do not use markdown symbols.
- Do not use bullet points.
- Do not produce generic strategy advice.
- Do not discuss innovation, market expansion, supply chains,
  regulation, environmental issues or digital transformation.
- Do not repeat the same recommendation in multiple sections.
- Each section must contain one short paragraph.
- Maximum 300 words in total.
"""
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            temperature=0.1,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You write concise, evidence-based strategic "
                        "commentary for senior customer-retention "
                        "leaders. Use only the supplied churn portfolio "
                        "evidence and follow the requested section "
                        "markers exactly."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )

        return response.choices[0].message.content


def generate_ai_summary(
    customer,
    prediction,
):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY was not found. Add it to the project .env file."
        )

    client = Groq(
        api_key=api_key,
    )

    prompt = f"""
You are a Senior Customer Retention Consultant.

Write a concise customer decision brief using only the
customer information and prediction supplied below.

Do not infer customer satisfaction, loyalty, adaptability,
payment consistency, service quality, or behaviour unless
that information is explicitly provided.

Customer Information

Contract:
{customer.get("contract")}

Monthly Charge:
${customer.get("monthly_charge", 0)}

Total Revenue:
${customer.get("total_revenue", 0)}

Tenure:
{customer.get("tenure_in_months", 0)} months

Payment Method:
{customer.get("payment_method")}

Internet Service:
{customer.get("internet_service")}

Prediction

Risk Level:
{prediction["risk_level"]}

Churn Probability:
{prediction["probability"]:.2%}

Recommendation:
{prediction["recommendation"]}

Return exactly these four sections:

Executive Summary:
Summarise the customer's predicted risk and business value
in no more than two sentences.

Key Drivers:
Mention only supplied customer attributes that are relevant.
Do not claim that an attribute caused the prediction unless
that causal relationship is explicitly known.

Business Risk:
Explain the likely financial or retention impact in one or
two sentences. Do not exaggerate the risk.

Recommended Action:
Begin with a direct action statement.
Include a clear review timeline.
State whether immediate intervention is required.

Rules:

- Plain text only.
- Do not use markdown symbols or bullet points.
- Do not add unsupported assumptions.
- Do not repeat the same idea across sections.
- Maximum 200 words.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": (
                    "You write precise, evidence-based customer retention "
                    "briefs for business decision-makers. Use only the facts "
                    "provided and avoid unsupported assumptions."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.choices[0].message.content
