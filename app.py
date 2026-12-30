import streamlit as st
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    base_url="http://localhost:12434/engines/llama.cpp/v1",
    api_key="dummy",
    model="ai/qwen3:0.6B-Q4_K_M",
)

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history = []

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt="You are a General Knowledge Expert!",
    checkpointer=st.session_state.memory,
)

st.title("Local Chatbot")
st.markdown("Local Bot with Langchain")

for message in st.session_state.history:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask Anything!")
if query:
    st.session_state.history.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)

    result = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        {"configurable": {"thread_id": "1"}},
    )

    response = result["messages"][-1].text
    st.session_state.history.append({"role": "ai", "content": response})
    st.chat_message("ai").markdown(response)
