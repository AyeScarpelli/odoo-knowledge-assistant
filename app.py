from src.openai_client import preguntar_openai
from src.retriever import buscar_contexto
import streamlit as st

st.set_page_config(
    page_title="Odoo Knowledge Assistant",
    page_icon="assets/chatbot_icon.png",
    layout="wide"
)

col1, col2 = st.columns([1, 8], vertical_alignment="center")

with col1:
    st.image("assets/chatbot_icon.png", width=200)

with col2:
    st.title("Odoo Knowledge Assistant")
    st.caption("La solución, al alcance de una pregunta.")

st.divider()

st.write("""
Plataforma de consulta inteligente que permite obtener respuestas
precisas a partir de documentación técnica.
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for mensaje in st.session_state.messages:
    with st.chat_message(mensaje["role"]):
        st.markdown(mensaje["content"])

pregunta = st.chat_input("Escribí tu consulta...")

if pregunta:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": pregunta
        }
    )

    with st.chat_message("user"):
        st.markdown(pregunta)

    with st.spinner("Buscando información..."):

        contexto = buscar_contexto(
            st.session_state.messages,
            pregunta
        )

        respuesta = preguntar_openai(
            contexto,
            pregunta
        )

    with st.chat_message("assistant"):
        st.markdown(respuesta)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": respuesta
        }
    )