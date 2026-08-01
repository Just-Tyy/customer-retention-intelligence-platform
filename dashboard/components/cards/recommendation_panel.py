"""
Business Recommendation Panel.
"""

import html

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_recommendation(
    recommendation: str,
):
    """
    Render the customer retention recommendation.
    """

    safe_recommendation = html.escape(str(recommendation))

    content = f"""
    <p>
        {safe_recommendation}
    </p>

    <div class="executive-report-card__action-list">

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                1
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Monitor Customer Engagement
                </div>

                <div class="executive-report-card__action-description">
                    Track meaningful changes in customer activity
                    and service interactions.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                2
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Review the Account Periodically
                </div>

                <div class="executive-report-card__action-description">
                    Reassess the customer after the recommended
                    review period or when new information becomes
                    available.
                </div>
            </div>
        </div>

        <div class="executive-report-card__action">
            <span class="executive-report-card__action-number">
                3
            </span>

            <div>
                <div class="executive-report-card__action-title">
                    Maintain the Customer Experience
                </div>

                <div class="executive-report-card__action-description">
                    Continue delivering consistent service and
                    support appropriate to the customer's current
                    risk profile.
                </div>
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title="Business Recommendation",
        label="Customer Retention Response",
        content=content,
        tone="info",
    )
