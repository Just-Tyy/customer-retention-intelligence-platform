"""
Reusable customer prediction form.
"""

import streamlit as st


def render_customer_form():
    """
    Render the customer prediction form.

    Returns
    -------
    dict | None
        Customer data if submitted,
        otherwise None.
    """

    with st.form(
        "customer_prediction_form",
        clear_on_submit=False,
    ):
        st.subheader("Customer Information")

        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox(
                "Gender",
                [
                    "Male",
                    "Female",
                ],
            )

            senior_citizen = st.selectbox(
                "Senior Citizen",
                [
                    0,
                    1,
                ],
            )

            partner = st.selectbox(
                "Partner",
                [
                    "Yes",
                    "No",
                ],
            )

            dependents = st.selectbox(
                "Dependents",
                [
                    "Yes",
                    "No",
                ],
            )

            tenure = st.number_input(
                "Tenure (Months)",
                min_value=0,
                value=12,
            )

        with col2:
            monthly_charge = st.number_input(
                "Monthly Charge",
                min_value=0.0,
                value=70.0,
            )

            total_revenue = st.number_input(
                "Total Revenue",
                min_value=0.0,
                value=840.0,
            )

            contract = st.selectbox(
                "Contract",
                [
                    "Month-to-month",
                    "One year",
                    "Two year",
                ],
            )

            payment_method = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Bank transfer",
                    "Credit card",
                    "Mailed check",
                ],
            )

            paperless_billing = st.selectbox(
                "Paperless Billing",
                [
                    "Yes",
                    "No",
                ],
            )

        st.divider()

        st.subheader("Service Information")

        col3, col4 = st.columns(2)

        with col3:
            phone_service = st.selectbox(
                "Phone Service",
                [
                    "Yes",
                    "No",
                ],
            )

            multiple_lines = st.selectbox(
                "Multiple Lines",
                [
                    "Yes",
                    "No",
                    "No phone service",
                ],
            )

            internet_service = st.selectbox(
                "Internet Service",
                [
                    "Fiber optic",
                    "DSL",
                    "No",
                ],
            )

        with col4:
            online_security = st.selectbox(
                "Online Security",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

            online_backup = st.selectbox(
                "Online Backup",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

            tech_support = st.selectbox(
                "Tech Support",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

            device_protection = st.selectbox(
                "Device Protection",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

            streaming_tv = st.selectbox(
                "Streaming TV",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                [
                    "Yes",
                    "No",
                    "No internet service",
                ],
            )

        submitted = st.form_submit_button(
            "Predict Customer Churn",
            width="stretch",
        )

        if not submitted:
            return None

        return {
            "gender": gender,
            "senior_citizen": senior_citizen,
            "partner": partner,
            "dependents": dependents,
            "tenure_in_months": tenure,
            "phone_service": phone_service,
            "multiple_lines": multiple_lines,
            "internet_service": internet_service,
            "online_security": online_security,
            "online_backup": online_backup,
            "device_protection": device_protection,
            "tech_support": tech_support,
            "streaming_tv": streaming_tv,
            "streaming_movies": streaming_movies,
            "contract": contract,
            "paperless_billing": paperless_billing,
            "payment_method": payment_method,
            "monthly_charge": monthly_charge,
            "total_revenue": total_revenue,
        }
