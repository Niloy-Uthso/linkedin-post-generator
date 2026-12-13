import streamlit as st
from pipeline import pipeline
from langchain_core.messages import AIMessage, HumanMessage
from writers import tech_chain, general_chain
st.title("AI LinkedIn Post Generator")

topic = st.text_input("Topic")
language = st.selectbox("Language", ["English", "Bengali", "Spanish"])

if st.button("Generate") and topic:
    with st.spinner("Writing..."):
        result = pipeline.invoke({"topic": topic, "language": language})
    st.session_state.result = result
    st.session_state.history = []

if "result" in st.session_state:
    result = st.session_state.result
    writer = "Tech Writer" if result["category"] == "tech" else "General Writer"
    st.info(f"Category: {result['category']} → {writer}")
    st.write(result["post"])

    with st.form("edit", clear_on_submit=True):
        change = st.text_input("What should I change?")
        submitted = st.form_submit_button("Update post")

    if submitted and change:
        chain = tech_chain if result["category"] == "tech" else general_chain
        st.session_state.history += [AIMessage(result["post"]), HumanMessage(change)]
        with st.spinner("Rewriting..."):
            result["post"] = chain.invoke({
                "topic": result["topic"],
                "language": result["language"],
                "history": st.session_state.history,
            })
        st.rerun()