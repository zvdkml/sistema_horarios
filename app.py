import streamlit as st
import pandas as pd
from lector_excel import cargar_excel
from generador import generar_horario_inteligente
from asistente import preguntar, guardar_memoria

# 🔧 CONFIG
st.set_page_config(page_title="Sistema de Horarios", layout="wide")

# 🎨 ESTILO
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}
.card {
    background-color: #020617;
    padding: 20px;
    border-radius: 15px;
}
.stButton button {
    background: linear-gradient(90deg, #2563eb, #1e40af);
    color: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# 🧠 HEADER
st.markdown("""
<div class="card">
    <h1>🎓 Sistema Inteligente de Horarios</h1>
</div>
""", unsafe_allow_html=True)

# 📂 MENÚ
menu = st.radio(
    "",
    ["🏠 Inicio", "📂 Datos", "📅 Horario", "🤖 Asistente"],
    horizontal=True
)

# 🏠 INICIO
if menu == "🏠 Inicio":
    st.write("Bienvenido 👋")

# 📂 DATOS
elif menu == "📂 Datos":
    st.subheader("Subir Excel")

    col1, col2 = st.columns(2)

    with col1:
        cursos_file = st.file_uploader("Cursos", key="cursos_file")

    with col2:
        docentes_file = st.file_uploader("Docentes", key="docentes_file")

    if cursos_file is not None and docentes_file is not None:

        cursos = cargar_excel(cursos_file)
        docentes = cargar_excel(docentes_file)

        # 🔥 NORMALIZAR (MUY IMPORTANTE)
        if cursos is not None:
            cursos["Curso"] = cursos["Curso"].astype(str).str.strip().str.lower()

        if docentes is not None:
            docentes["Curso"] = docentes["Curso"].astype(str).str.strip().str.lower()

        if cursos is None or cursos.empty:
            st.error("Error en cursos")
        elif docentes is None or docentes.empty:
            st.error("Error en docentes")
        else:
            st.session_state["cursos"] = cursos
            st.session_state["docentes"] = docentes

            st.success("Datos cargados correctamente")

            st.dataframe(cursos)
            st.dataframe(docentes)

# 📅 HORARIO
elif menu == "📅 Horario":

    if "cursos" in st.session_state and "docentes" in st.session_state:

        if st.button("⚙️ Generar horario"):

            st.write("🔥 Generando...")

            # 🔥 GENERAR PRIMERO
            horario, conflictos = generar_horario_inteligente(
                st.session_state["cursos"],
                st.session_state["docentes"]
            )

            # DEBUG
            st.write("DEBUG horario:", horario)

            df = pd.DataFrame(horario)

            st.subheader("Resultado")
            st.dataframe(df)

            # 📊 TABLA SEMANAL
            if not df.empty:
                df["Detalle"] = (
                    df["Curso"] + " | " +
                    df["Docente"] + " | " +
                    df["Aula"]
                )

                tabla = df.pivot_table(
                    index="Hora",
                    columns="Día",
                    values="Detalle",
                    aggfunc="first"
                )

                orden = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
                tabla = tabla.reindex(columns=orden)

                st.subheader("📅 Horario semanal")
                st.dataframe(tabla)

            # ⚠️ conflictos
            if conflictos:
                for c in conflictos:
                    st.error(c)
            else:
                st.success("Sin conflictos 🎉")

    else:
        st.warning("Primero carga datos")

# 🤖 ASISTENTE
elif menu == "🤖 Asistente":

    mensaje = st.text_input("Escribe algo")

    if mensaje:
        guardar_memoria(mensaje)

        if "generar horario" in mensaje.lower():
            if "cursos" in st.session_state:
                horario, _ = generar_horario_inteligente(
                    st.session_state["cursos"],
                    st.session_state["docentes"]
                )
                st.dataframe(pd.DataFrame(horario))
            else:
                st.warning("Carga datos primero")
        else:
            st.write(preguntar(mensaje))