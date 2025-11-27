import streamlit as st
from langchain_ollama import ChatOllama
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate
from tools import TOOLS

st.set_page_config(page_title="Career Agent", page_icon="💼")

st.title("Career Counseling AI Agent")

# Memory
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# LLM
llm = ChatOllama(
    model="llama3.2",
    temperature=0.2,
    base_url="http://localhost:11434"
)

# ---------- FIXED PROMPT (NOW INCLUDES agent_scratchpad) -----------
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a career assistant AI.\n"
        "Use tools when helpful.\n\n"
        "Conversation history so far:\n{chat_history}\n"
    ),
    ("human", "{input}"),
    ("assistant", "{agent_scratchpad}")
])

# Build agent
agent = create_openai_tools_agent(
    llm=llm,
    tools=TOOLS,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=TOOLS,
    memory=memory,
    verbose=True
)

# UI Chat history
if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# User input
user_msg = st.chat_input("Ask a career question...")

if user_msg:
    st.session_state.msgs.append({"role": "human", "content": user_msg})
    with st.chat_message("human"):
        st.write(user_msg)

    with st.chat_message("assistant"):
        result = agent_executor.invoke({
            "input": user_msg,
            "chat_history": memory.chat_memory.messages
        })

        answer = result["output"]
        st.write(answer)

        st.session_state.msgs.append({"role": "assistant", "content": answer})
