# 🤖 Odoo Knowledge Assistant

**La solución, al alcance de una pregunta.**

Odoo Knowledge Assistant es un asistente inteligente basado en Inteligencia Artificial que permite consultar documentación técnica utilizando búsqueda semántica (Retrieval-Augmented Generation - RAG).

El proyecto procesa documentos PDF, genera embeddings mediante Hugging Face, almacena la información en un índice vectorial FAISS y utiliza Groq como modelo de lenguaje para responder consultas de forma rápida y precisa.

Aunque fue desarrollado utilizando la documentación pública de Odoo como caso de uso, su arquitectura fue diseñada como una **plataforma reutilizable de consulta documental**, permitiendo adaptarla fácilmente a cualquier organización o dominio simplemente reemplazando la base documental.

---

# Características

- Consulta documentación mediante lenguaje natural.
- Búsqueda semántica utilizando FAISS.
- Embeddings generados con Hugging Face.
- Respuestas generadas mediante Groq.
- Interfaz web desarrollada con Streamlit.
- Memoria conversacional durante la sesión.
- Arquitectura modular y escalable.
- Fácil adaptación a diferentes repositorios documentales.

---

# Plataforma reutilizable

Si bien este proyecto utiliza la documentación oficial de Odoo como ejemplo de implementación, su arquitectura permite reutilizarlo para cualquier repositorio documental.

Al reemplazar los documentos contenidos en la carpeta `documents/` y regenerar la base vectorial, el asistente puede adaptarse a distintos escenarios, como:

- Manuales corporativos.
- Procedimientos internos.
- Documentación técnica.
- Normativas de calidad.
- Políticas de Recursos Humanos.
- Documentación legal.
- Bases de conocimiento empresariales.

De esta forma, **Odoo Knowledge Assistant** representa una solución reutilizable para la gestión y consulta inteligente del conocimiento organizacional.

---

# Arquitectura

```text
                 Usuario
                    │
                    ▼
          Interfaz Streamlit
                    │
                    ▼
        Consulta del usuario
                    │
                    ▼
        Retriever (FAISS + RAG)
                    │
                    ▼
       Documentación indexada
                    │
                    ▼
        Contexto más relevante
                    │
                    ▼
              Groq (LLM)
                    │
                    ▼
          Respuesta al usuario
```

---

# Tecnologías utilizadas

- Python 3.11
- Streamlit
- LangChain
- FAISS
- Hugging Face Embeddings
- Groq API
- PyMuPDF

---

# Estructura del proyecto

```text
odoo-ai-assistant/
│
├── assets/
├── db/
├── documents/
├── src/
│   ├── document_loader.py
│   ├── openai_client.py
│   ├── retriever.py
│   └── vector_store.py
│
├── app.py
├── crear_base.py
├── requirements.txt
├── README.md
└── .env.example
```

---

# Instalación

Clonar el repositorio:

```bash
git clone https://github.com/AyeScarpelli/odoo-knowledge-assistant.git
```

Ingresar al proyecto:

```bash
cd odoo-knowledge-assistant
```

Crear un entorno virtual:

```bash
python -m venv .venv311
```

Activar el entorno (Windows):

```bash
.venv311\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

# Configuración

Crear un archivo `.env` basado en `.env.example`.

```text
GROQ_API_KEY=TU_API_KEY
```

---

# Generar la base documental

Colocar los documentos PDF dentro de la carpeta:

```text
documents/
```

Luego ejecutar:

```bash
python crear_base.py
```

Esto generará automáticamente el índice vectorial dentro de la carpeta:

```text
db/
```

---

# Ejecutar la aplicación

```bash
streamlit run app.py
```

---

# Funcionamiento

1. El usuario realiza una consulta en lenguaje natural.
2. El sistema genera el embedding de la pregunta.
3. FAISS recupera los fragmentos más relevantes de la documentación.
4. Ese contexto se envía al modelo de lenguaje de Groq.
5. El modelo genera una respuesta basada en la documentación disponible.

---

# Capturas de pantalla

· Pantalla principal

![Pantalla principal](assets/Odoo-Knowledge-Assistant.png)

---

· Ejemplo de consulta

![Consulta](assets/Odoo-Knowledge-Assistant2.png)

---

· Evidencia del despliegue en Oracle Cloud

![Oracle Cloud](assets/Evidencia%20de%20conexion%20Oracle%20Cloud.png)

---
· Video demostrativo

Puede verse una demostración completa del funcionamiento del asistente en:

https://drive.google.com/file/d/1sMUT-mhdaw2BBIALBU6tjWghe0NI5p_u/view?usp=sharing
---
# Despliegue

La aplicación fue desplegada en una máquina virtual de Oracle Cloud Infrastructure (OCI), utilizando Ubuntu Server como entorno de ejecución.

El asistente procesa la documentación local mediante una base vectorial FAISS y responde consultas utilizando la API de Groq como modelo de lenguaje.

# Autora

**Ayelén Mabel Scarpelli**

Proyecto desarrollado como demostración de una plataforma inteligente de consulta documental basada en Inteligencia Artificial Generativa, utilizando técnicas de Retrieval-Augmented Generation (RAG), búsqueda semántica y modelos de lenguaje de última generación.

La solución fue implementada utilizando documentación pública de Odoo como caso de uso, aunque su arquitectura fue diseñada para ser reutilizable y aplicable a diferentes organizaciones, procesos y dominios de conocimiento.

---

## Licencia

Este proyecto se distribuye con fines educativos y de demostración tecnológica. La documentación utilizada como ejemplo corresponde a documentación pública de Odoo.
