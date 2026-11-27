
import streamlit as st

st.set_page_config(
    page_title="✨ El Purgatorio para Niños",
    page_icon="🕊️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f0f4ff 0%, #e0c3fc 50%, #8ec5fc 100%);
    }
    h1, h2, h3 {
        text-align: center;
        color: #6b21a8 !important;
        font-weight: 800;
    }
    .titulo-grande {
        font-size: 3rem;
        margin-bottom: 0.2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .subtitulo {
        font-size: 1.3rem;
        color: #8e2de2;
        margin-bottom: 2rem;
    }
    .card {
        padding: 20px;
        border-radius: 20px;
        margin: 10px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        font-size: 1.1rem;
    }
    .mito {
        background: linear-gradient(135deg, #ffe5e5 0%, #ffc8dd 100%);
        border-left: 8px solid #ff4d6d;
    }
    .verdad {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        border-left: 8px solid #4a90e2;
    }
    .caja-biblia {
        background: linear-gradient(135deg, #fff7e6 0%, #ffe082 100%);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        border: 2px dashed #ffb300;
    }
    .stButton>button {
        border-radius: 12px;
        font-weight: 700;
        font-size: 1rem;
        padding: 0.6em 1.2em;
        background: linear-gradient(135deg, #6b21a8 0%, #8e2de2 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 8px rgba(107,33,168,0.3);
        transition: transform 0.1s;
    }
    .stButton>button:hover {
        transform: scale(1.05);
    }
    .estrellas {
        text-align: center;
        font-size: 1.4rem;
        color: #ffb300;
        margin-top: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "estrellas" not in st.session_state:
    st.session_state.estrellas = 0
if "visitadas" not in st.session_state:
    st.session_state.visitadas = set()

st.sidebar.title("🌟 Tu Aventura")
st.sidebar.markdown(f"### Estrellas: {st.session_state.estrellas} / 4")
progreso = len(st.session_state.visitadas) / 4
st.sidebar.progress(progreso)
st.sidebar.markdown("---")
st.sidebar.markdown("Recorre las pestañas de arriba, juega y gana estrellas ✨")

st.markdown('<h1 class="titulo-grande">✨ El Purgatorio para Niños</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitulo">Aprende con la Biblia, colores y juegos 📖🕊️</p>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📖 Mitos y Verdades",
    "💔 El Pecado",
    "🤝 Jesús lo dijo",
    "🔥 Pablo y el fuego"
])

with tab1:
    st.markdown("## 📖 ¿Qué es el Purgatorio?")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### ❌ Mitos (Lo que NO es)")
        st.markdown('<div class="card mito">No es un tercer lugar final (ni cielo, ni infierno, ni purgatorio para siempre).</div>', unsafe_allow_html=True)
        st.markdown('<div class="card mito">No es una "sala de espera" aburrida.</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### ✅ Verdad (Lo que SÍ es)")
        st.markdown('<div class="card verdad">Es limpiar el alma de las personas que ya aman a Dios, antes de entrar al cielo.</div>', unsafe_allow_html=True)
    if st.button("¡Ya lo entendí! ✨", key="btn1"):
        st.session_state.visitadas.add("tab1")
        st.session_state.estrellas += 1
        st.balloons()
        st.success("¡Ganaste tu primera estrella! 🌟")

with tab2:
    st.markdown("## 💔 El Pecado y sus Efectos")
    st.markdown("El pecado deja dos marcas:")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🔴 Pena Eterna")
        st.markdown("Es alejarse de Dios para siempre. <br><b>Romanos 6:23</b>: *La paga del pecado es la muerte.*", unsafe_allow_html=True)
    with col2:
        st.markdown("### 🟡 Pena Temporal")
        st.markdown("Es limpiar las manchas del pecado. <br><b>Colosenses 1:24</b>: *Completar lo que falta en las tribulaciones de Cristo.*", unsafe_allow_html=True)
    st.info("Jesús pagó la pena eterna en la cruz, pero el alma debe estar limpia para entrar al cielo.")
    
    with st.expander("📚 Ver las citas bíblicas"):
        st.markdown("**Romanos 6:23** — Porque la paga del pecado es la muerte, pero la dádiva de Dios es la vida eterna en Cristo Jesús.")
        st.markdown("**Colosenses 1:24** — Ahora me regocijo en los sufrimientos por ustedes, y completo lo que falta a las tribulaciones de Cristo.")
    
    respuesta = st.radio("¿Qué pagó Jesús en la cruz?", [
        "La pena eterna",
        "Todo, para que nadie sufra nunca",
        "Nada"
    ], key="quiz2")
    if st.button("Responder 🎯", key="btn2"):
        if respuesta == "La pena eterna":
            st.success("¡Correcto! Jesús pagó la pena eterna ❤️")
            st.session_state.visitadas.add("tab2")
            st.session_state.estrellas += 1
            st.balloons()
        else:
            st.error("Intenta otra vez 🤔")

with tab3:
    st.markdown("## 🤝 Jesús lo dijo")
    st.markdown("### Mateo 5:25-26")
    st.markdown('<div class="caja-biblia">"No saldrás de allí hasta que pagues el último centavo."</div>', unsafe_allow_html=True)
    st.markdown("Imagina que debes dinero a un amigo. Jesús dice que hay que pagar todo antes de seguir adelante. **El purgatorio no es el infierno**: del infierno no se sale, pero del purgatorio sí se sale para entrar al cielo.")
    monto = st.slider("¿Cuánto falta para pagar el último centavo?", 0, 100, 50)
    st.write(f"Faltan {monto} monedas 💰")
    if st.button("Pagar el último centavo 💸", key="btn3"):
        st.success("¡La deuda se pagó! Puedes entrar al cielo 🏰")
        st.session_state.visitadas.add("tab3")
        st.session_state.estrellas += 1
        st.balloons()

with tab4:
    st.markdown("## 🔥 Pablo y el fuego")
    st.markdown("### 1 Corintios 3:11-15")
    st.markdown('<div class="caja-biblia">La obra de cada uno pasará por fuego... "Sufrirá pérdida, pero él se salvará, aunque así como por fuego."</div>', unsafe_allow_html=True)
    st.markdown("Es como construir una casa: si usas materiales buenos, resiste el fuego. Si usas materiales débiles, se quema, pero la persona sigue salvada si cree en Jesús.")
    opcion = st.selectbox("¿Qué le pasa a quien construye mal pero cree en Jesús?", [
        "Se pierde para siempre",
        "Se salva, aunque como por fuego",
        "No le pasa nada"
    ], key="quiz4")
    if st.button("Ver respuesta 🕊️", key="btn4"):
        if opcion == "Se salva, aunque como por fuego":
            st.success("¡Correcto! Se salva, pero su obra pasa por el fuego 🔥")
            st.session_state.visitadas.add("tab4")
            st.session_state.estrellas += 1
            st.balloons()
        else:
            st.error("Intenta otra vez 🤔")

st.divider()

st.markdown("## 🙏 Tu oración")
oracion = st.text_input("Escribe algo bonito para Jesús o para alguien que amas:")
if st.button("Enviar oración al cielo 🕊️"):
    if oracion.strip():
        st.toast("Tu oración fue enviada 🌟")
        st.snow()
        st.success("¡Qué lindo detalle! Jesús te escucha siempre.")
    else:
        st.warning("Escribe algo antes de enviar 😊")

st.markdown(f'<div class="estrellas">Estrellas totales: {st.session_state.estrellas} / 4</div>', unsafe_allow_html=True)

if st.session_state.estrellas == 4:
    st.balloons()
    st.markdown("### 🎉 ¡Has completado la aventura! Eres un experto en el Purgatorio.")
