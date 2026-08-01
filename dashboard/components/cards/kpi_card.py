import streamlit as st


def render_kpi(
    title,
    value,
):

    with st.container(border=True):
        st.caption(title)

        st.markdown(f"# {value}")
