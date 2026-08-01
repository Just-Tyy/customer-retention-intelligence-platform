"""
Executive Insights Section.
"""

import streamlit as st

from app.components.cards.executive_report_card import (
    render_executive_card,
)


def render_executive_insights(
    high_pct,
    medium_pct,
    low_pct,
    avg_prob,
):
    """
    Render Executive Insights section.
    """

    st.markdown("## Executive Insights")

    # DETERMINE PORTFOLIO STATUS
    if high_pct >= 40:
        portfolio_status = "High Portfolio Risk"

        portfolio_message = (
            "A substantial portion of customers is currently "
            "classified as High Risk. Immediate and coordinated "
            "retention intervention is strongly recommended."
        )

        portfolio_tone = "danger"

        attention_level = "Critical"

    elif high_pct >= 20:
        portfolio_status = "Moderate Portfolio Risk"

        portfolio_message = (
            "The High-Risk customer share indicates meaningful "
            "retention pressure. Targeted campaigns should be "
            "prioritised before financial exposure increases."
        )

        portfolio_tone = "warning"

        attention_level = "Elevated"

    else:
        portfolio_status = "Healthy Customer Portfolio"

        portfolio_message = (
            "The current High-Risk customer share remains "
            "relatively low, suggesting that overall customer "
            "retention is currently stable."
        )

        portfolio_tone = "success"

        attention_level = "Controlled"

    # EXECUTIVE PORTFOLIO INSIGHT
    portfolio_content = f"""
    <p>
        {portfolio_message}
    </p>

    <div class="executive-report-card__metric-grid">

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Portfolio Status
            </div>

            <div class="executive-report-card__metric-value">
                {portfolio_status}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Management Attention
            </div>

            <div class="executive-report-card__metric-value">
                {attention_level}
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                High-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {high_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Medium-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {medium_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Low-Risk Customers
            </div>

            <div class="executive-report-card__metric-value">
                {low_pct:.1f}%
            </div>
        </div>

        <div class="executive-report-card__metric">
            <div class="executive-report-card__metric-label">
                Average Churn Probability
            </div>

            <div class="executive-report-card__metric-value">
                {avg_prob:.1f}%
            </div>
        </div>

    </div>
    """

    render_executive_card(
        title=portfolio_status,
        label="Executive Portfolio Assessment",
        content=portfolio_content,
        tone=portfolio_tone,
    )

    # RECOMMENDED BUSINESS RESPONSE
    if high_pct >= 30:
        response_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Prioritise High-Risk customers
                    </div>

                    <div class="executive-report-card__action-description">
                        Begin immediate outreach with customers
                        showing the greatest churn probability and
                        financial value.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Offer targeted retention incentives
                    </div>

                    <div class="executive-report-card__action-description">
                        Use personalised offers and contract options
                        where intervention is financially justified.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Assign Customer Success ownership
                    </div>

                    <div class="executive-report-card__action-description">
                        Allocate named owners to priority accounts and
                        monitor customer outcomes over the next 30 days.
                    </div>
                </div>
            </div>

        </div>
        """

        response_tone = "danger"

    elif high_pct >= 15:
        response_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Begin proactive retention campaigns
                    </div>

                    <div class="executive-report-card__action-description">
                        Engage customers before their risk levels
                        increase further.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Focus on contract upgrades
                    </div>

                    <div class="executive-report-card__action-description">
                        Encourage suitable customers to move toward
                        longer-term contract arrangements.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Continue behavioural monitoring
                    </div>

                    <div class="executive-report-card__action-description">
                        Track changes in engagement, service use and
                        account behaviour.
                    </div>
                </div>
            </div>

        </div>
        """

        response_tone = "warning"

    else:
        response_content = """
        <div class="executive-report-card__action-list">

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    1
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Continue current customer engagement
                    </div>

                    <div class="executive-report-card__action-description">
                        Maintain consistent customer communication
                        and service delivery.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    2
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Strengthen loyalty initiatives
                    </div>

                    <div class="executive-report-card__action-description">
                        Use loyalty and engagement activities to
                        preserve the current portfolio position.
                    </div>
                </div>
            </div>

            <div class="executive-report-card__action">
                <span class="executive-report-card__action-number">
                    3
                </span>

                <div>
                    <div class="executive-report-card__action-title">
                        Monitor for future changes
                    </div>

                    <div class="executive-report-card__action-description">
                        Review movement between risk groups and respond
                        early if Medium- or High-Risk shares increase.
                    </div>
                </div>
            </div>

        </div>
        """

        response_tone = "info"

    render_executive_card(
        title="Recommended Business Response",
        label="Management Action Guidance",
        content=response_content,
        tone=response_tone,
    )

    st.divider()
