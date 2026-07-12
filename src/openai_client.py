from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def preguntar_openai(contexto, pregunta):

    respuesta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "Sos un asistente especializado en documentación técnica de Odoo. "
                    "Respondé únicamente utilizando la información proporcionada en el contexto. "
                    "Si la respuesta no está en el contexto, indicá claramente que no se encuentra "
                    "en la documentación disponible."
                )
            },
            {
                "role": "user",
                "content": f"""
Contexto:

{contexto}

Pregunta:

{pregunta}
"""
            }
        ],
        temperature=0.2
    )

    return respuesta.choices[0].message.content