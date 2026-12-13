"""
Simple Langchain Streamlit App with Groq
A beginner freindly version focusing on core-concepts
"""

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
import os

## Page Config
st.set_page_config(page_title="Simple Langchain Chatbot with Groq", page_icon="🤖")

# Title
st.title("🚀 Simple Langchain Chat with Groq")
st.markdown("Learn langchain basics with Groq's ultra-fast inference!")

with st.sidebar:
    st.header("Settings")

    ## API Key
    api_key = st.text_input("Groq API Key", type="password", help="GET Free API Key at console.groq.com")

    ## Model Selection
    model_name = st.selectbox("Model", ["groq:openai/gpt-oss-20b", "groq-chat-4.0"], index=0)

    # Clear Button
    if st.button("Clear Chat"):
        st.session_state["messages"] = []
        st.rerun()

# Initialize Chat History

if "messages" not in st.session_state:
    st.session_state["messages"] = []

## Initialize LLM
@st.cache_resource
def get_cache(api_key, model_name):
    if not api_key:
        return None

    ## Initliaze the GROQ Model
    llm = ChatGroq(groq_api_key=api_key, model_name=model_name, temperature=0.7, streaming=True)

    ## Create a prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user", "{question}")
    ])

    ## Create chain
    chain = prompt | llm | StrOutputParser()
    return chain

## get chain
chain = get_cache(api_key, model_name)

if not chain:
    st.warning("Please enter your Groq API Key to start chatting.")
    st.markdown("[GET Free API Key here](https://console.groq.com)")
else:
    ## Display the chat messages
    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    ## chat input
    if question:= st.chat_input("Ask me anything!"):
        # Add user message to chat history
        st.session_state["messages"].append({"role": "user", "content": question})

        with st.chat_message('user'):
            st.write(question)

        # Get the response from the chain
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                ## Stream response from Groq
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "▌")
                message_placeholder.markdown(full_response)

                # Add to history
                st.session_state["messages"].append({"role": "assistant", "content": full_response})

            except Exception as e:
                st.error(f"Error: {e}")

## Examples

st.markdown("---")
st.markdown("### 💡 Try these examples")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- What is Groq?")
    st.markdown("- Explain the difference between supervised and unsupervised learning.")
with col2:
    st.markdown("- How does a neural network work?")
    st.markdown("- What is the capital of France?")

# Footer
st.markdown("---")
st.markdown("Built with Langchain and Groq | Experience the speed ⚡")