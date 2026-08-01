import streamlit as st


def render_prediction_card(result):

    prediction = result["prediction"]

    probability = result["probability"]

    threshold = result["decision_threshold"]

    st.markdown("## Prediction Summary")

    with st.container(border=True):
        st.markdown(f"### {prediction}")

        st.progress(probability)

        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)

        with c1:
            st.metric(
                "Probability",
                f"{probability:.2%}",
            )

        with c2:
            st.metric(
                "Threshold",
                f"{threshold:.2f}",
            )
