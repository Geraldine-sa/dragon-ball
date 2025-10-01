import streamlit as st

st.set_page_config(page_title="Villanas de Disney Quiz", page_icon="🧙‍♀️")

st.title("🧙‍♀️ Villanas de Disney Quiz")
st.write("Responde correctamente las 5 preguntas para ver una mágica sorpresa de girasoles 🌻")

# Preguntas y respuestas
quiz = [
    {
        "pregunta": "¿Cuál es el nombre de la villana en 'La Sirenita'?",
        "opciones": ["Úrsula", "Maléfica", "Cruella", "Gothel"],
        "respuesta": "Úrsula"
    },
    {
        "pregunta": "¿Qué villana convierte a Aurora en 'La Bella Durmiente'?",
        "opciones": ["Madre Gothel", "Maléfica", "Lady Tremaine", "Úrsula"],
        "respuesta": "Maléfica"
    },
    {
        "pregunta": "¿Cómo se llama la villana de '101 dálmatas'?",
        "opciones": ["Cruella de Vil", "Madame Medusa", "Yzma", "Reina Grimhilde"],
        "respuesta": "Cruella de Vil"
    },
    {
        "pregunta": "¿Qué villana es la madrastra de Cenicienta?",
        "opciones": ["Madame Medusa", "Maléfica", "Lady Tremaine", "Gothel"],
        "respuesta": "Lady Tremaine"
    },
    {
        "pregunta": "¿Quién es la villana de 'Enredados' que mantiene a Rapunzel encerrada?",
        "opciones": ["Madre Gothel", "Maléfica", "Cruella", "Yzma"],
        "respuesta": "Madre Gothel"
    }
]

respuestas_usuario = []
correctas = 0

with st.form("quiz_form"):
    for i, item in enumerate(quiz):
        seleccion = st.radio(f"{i+1}. {item['pregunta']}", item["opciones"], key=f"q{i}")
        respuestas_usuario.append((seleccion, item["respuesta"]))
    enviado = st.form_submit_button("Enviar respuestas")

if enviado:
    for seleccion, correcta in respuestas_usuario:
        if seleccion == correcta:
            correctas += 1

    st.subheader(f"✅ Obtuviste {correctas} de 5 respuestas correctas")

    if correctas == 5:
        st.success("¡Excelente! Has respondido todo correctamente 🌻")
        with open("animation.html", "r", encoding="utf-8") as file:
            animacion = file.read()
        st.components.v1.html(animacion, height=500)
    else:
        st.info("Sigue intentando para desbloquear la animación de girasoles 🌻")
