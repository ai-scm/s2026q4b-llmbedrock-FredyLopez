
import streamlit as st

from services.bedrock_service import generate_response

st.set_page_config(
    page_title="CloudMentor AI",
    page_icon="☁️",
    layout="centered"
)

st.markdown("""
<style>

    .main-title {
        font-size: 2.4rem;
        font-weight: 700;
        text-align: center;
        color: #2563EB;
        margin-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #64748B;
        margin-bottom: 2rem;
    }

    .info-card {
        background-color: #EFF6FF;
        padding: 18px;
        border-radius: 12px;
        margin-bottom: 20px;
        color: #1E3A8A;
    }

</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []


st.markdown(
    '<div class="main-title">☁️ CloudMentor AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Tu tutor inteligente de AWS Cloud Practitioner'
    '</div>',
    unsafe_allow_html=True
)

with st.expander("¿Qué puedes aprender con CloudMentor AI?"):

    st.markdown("""
    Soy un asistente especializado en computación
    en la nube y servicios de Amazon Web Services.

    Puedo ayudarte a:

    - Comprender los fundamentos de Cloud Computing.
    - Aprender los principales servicios de AWS.
    - Comparar servicios y conocer sus diferencias.
    - Practicar preguntas de certificación.
    - Evaluar tus conocimientos.
    - Resolver dudas con ejemplos prácticos.
    """)

with st.sidebar:
    st.title("🎓 CloudMentor AI")
    st.markdown(
        "Tu espacio de aprendizaje para AWS."
    )
    st.divider()
    st.subheader("Herramientas")
    if st.button(
        "➕ Nueva conversación",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.markdown("### Temas de estudio")
    topics = [
        "Fundamentos de Cloud Computing",
        "Servicios de computación",
        "Almacenamiento AWS",
        "Bases de datos",
        "Redes y conectividad",
        "Seguridad en AWS",
        "Costos y facturación",
        "Preparación para CLF-C02"
    ]
    for topic in topics:
        st.markdown(f"- {topic}")
    st.divider()
    st.caption("Modelo: Amazon Nova Lite")
    st.caption("Powered by Amazon Bedrock")

if not st.session_state.messages:
    st.info(
        "¡Hola! Soy CloudMentor AI. "
        "Estoy aquí para ayudarte a dominar AWS. "
        "¿Qué te gustaría aprender hoy?"
    )
    st.markdown("### Algunas preguntas para comenzar")
    suggestions = [
        "¿Qué es Cloud Computing?",
        "¿Qué diferencia existe entre EC2 y Lambda?",
        "Explícame el modelo de responsabilidad compartida.",
        "Hazme cinco preguntas de Cloud Practitioner."
    ]
    columns = st.columns(2)

    for index, suggestion in enumerate(suggestions):
        with columns[index % 2]:
            if st.button(
                suggestion,
                use_container_width=True,
                key=f"suggestion_{index}"
            ):
                st.session_state.pending_question = suggestion
                st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input(
    "Escribe tu pregunta sobre AWS..."
)

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")

if question:
    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("assistant"):
        with st.spinner(
            "CloudMentor está preparando tu respuesta..."
        ):
            try:
                answer = generate_response(
                    history=st.session_state.messages[:-1],
                    user_message=question
                )
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(
                    "No fue posible generar la respuesta. "
                    "Verifica tu conexión con Amazon Bedrock."
                )

                st.session_state.messages.pop()

                st.exception(error)
