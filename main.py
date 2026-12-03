
import streamlit as st
import pandas as pd
import plotly.express as px
import random

# ==========================================
# 1. CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="Dashboard de estudiantes",
    page_icon="🎓",
    layout="wide"
)

# Paleta institucional
ROSA_OSCURO = "#CB7087"
ROSA_MEDIO = "#EDBECA"
ROSA_CLARO = "#FFD6DC"
CREMA = "#FFF1E4"

PALETA = [
    ROSA_OSCURO,
    ROSA_MEDIO,
    ROSA_CLARO,
    "#E8A1B2",
    "#B85F78"
]

# ==========================================
# 2. ESTILOS CSS
# ==========================================

st.markdown(f"""
<style>

.stApp {{
    background-color: {CREMA};
}}

[data-testid="stSidebar"] {{
    background-color: {ROSA_CLARO};
}}

h1 {{
    color: {ROSA_OSCURO};
    font-weight: 800;
}}

h2, h3 {{
    color: {ROSA_OSCURO};
}}

.metric-card {{
    background-color: white;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid {ROSA_OSCURO};
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
}}

.metric-label {{
    color: #777777;
    font-size: 14px;
    font-weight: 600;
}}

.metric-value {{
    color: {ROSA_OSCURO};
    font-size: 30px;
    font-weight: 800;
}}

.frase-card {{
    background-color: white;
    padding: 16px 20px;
    border-radius: 12px;
    border-left: 5px solid {ROSA_MEDIO};
    color: #66545A;
    font-style: italic;
    margin-bottom: 20px;
}}

.stTabs [data-baseweb="tab-list"] {{
    gap: 10px;
}}

.stTabs [data-baseweb="tab"] {{
    background-color: {ROSA_CLARO};
    border-radius: 10px;
    padding: 12px 22px;
    color: #704653;
    font-weight: 600;
}}

.stTabs [aria-selected="true"] {{
    background-color: {ROSA_OSCURO} !important;
    color: white !important;
}}

div[data-testid="stExpander"] {{
    background-color: white;
    border-radius: 12px;
}}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. CARGAR Y LIMPIAR DATOS
# ==========================================

@st.cache_data
def cargar_datos():

    ruta = r"data_base\Estudiantes_Matriculados_en_Programas_Académicos_-_Institución_Universitaria_Colegio_Mayor_de_Antioquia_20261126.csv"

    df = pd.read_csv(ruta, encoding="utf-8-sig")

    df.columns = df.columns.str.strip()

    return df


try:
    df = cargar_datos()

except Exception as e:
    st.error(f"No fue posible cargar el archivo: {e}")
    st.stop()


# Columnas que utilizaremos
columnas = [
    "TIPO INSCRIPCION",
    "PROGRAMA",
    "SEXO BIOLOGICO"
]

# Verificar columnas
faltantes = [col for col in columnas if col not in df.columns]

if faltantes:
    st.error(f"No se encontraron las columnas: {faltantes}")
    st.stop()

# Limpiar categorías
for col in columnas:
    df[col] = (
        df[col]
        .fillna("Sin dato")
        .astype(str)
        .str.strip()
        .replace("", "Sin dato")
    )


# ==========================================
# 4. ENCABEZADO
# ==========================================

st.markdown(
    f"""
    <div style="
        background: linear-gradient(110deg, {ROSA_OSCURO}, {ROSA_MEDIO});
        padding: 28px;
        border-radius: 18px;
        margin-bottom: 20px;
    ">
        <h1 style="color:white; margin:0;">
            🎓 Dashboard de estudiantes matriculados
        </h1>
        <p style="color:white; font-size:16px; margin-bottom:0;">
            Análisis estadístico de la población estudiantil
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 5. FILTROS INTERACTIVOS
# ==========================================

st.sidebar.title("🔎 Panel de filtros")
st.sidebar.write("Selecciona las categorías para explorar los datos.")

df_filtrado = df.copy()


def crear_filtro(data, columna, clave):

    opciones = sorted(data[columna].unique().tolist())

    opciones = ["Todos"] + opciones

    # Evitar selecciones antiguas que ya no estén disponibles
    if st.session_state.get(clave) not in opciones:
        st.session_state[clave] = "Todos"

    seleccion = st.sidebar.selectbox(
        columna,
        opciones,
        key=clave
    )

    if seleccion != "Todos":
        data = data[data[columna] == seleccion]

    return data


# Los filtros se actualizan progresivamente

df_filtrado = crear_filtro(
    df_filtrado,
    "TIPO INSCRIPCION",
    "filtro_tipo"
)

df_filtrado = crear_filtro(
    df_filtrado,
    "PROGRAMA",
    "filtro_programa"
)

df_filtrado = crear_filtro(
    df_filtrado,
    "SEXO BIOLOGICO",
    "filtro_sexo"
)

st.sidebar.divider()

st.sidebar.caption(
    "Los filtros están relacionados entre sí. "
    "Las opciones disponibles dependen de las selecciones anteriores."
)

if st.sidebar.button("🔄 Restablecer filtros", width="stretch"):

    for clave in ["filtro_tipo", "filtro_programa", "filtro_sexo"]:
        st.session_state[clave] = "Todos"

    st.rerun()


# ==========================================
# 6. INDICADORES GENERALES
# ==========================================

st.subheader("Resumen general")

total_estudiantes = len(df_filtrado)

total_programas = df_filtrado["PROGRAMA"].nunique()

total_tipos = df_filtrado["TIPO INSCRIPCION"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL DE ESTUDIANTES</div>
        <div class="metric-value">{total_estudiantes:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">PROGRAMAS ACADÉMICOS</div>
        <div class="metric-value">{total_programas}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TIPOS DE INSCRIPCIÓN</div>
        <div class="metric-value">{total_tipos}</div>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# ==========================================
# 7. FUNCIONES PARA LOS GRÁFICOS
# ==========================================

def generar_conteo(data, columna):

    conteo = (
        data[columna]
        .value_counts()
        .rename_axis("Categoria")
        .reset_index(name="Cantidad")
    )

    return conteo


def estilo_grafico(fig, titulo):

    fig.update_layout(
        title=dict(
            text=titulo,
            font=dict(size=20, color=ROSA_OSCURO)
        ),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Arial",
            size=12,
            color="#66545A"
        ),
        margin=dict(l=30, r=30, t=70, b=40),
        height=480,
        hoverlabel=dict(
            bgcolor=CREMA,
            font_color=ROSA_OSCURO
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#F5E5E8",
            zeroline=False
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False
        )
    )

    return fig


def grafico_barras(data, columna, titulo):

    conteo = generar_conteo(data, columna)

    if conteo.empty:
        st.info("No hay información disponible para esta selección.")
        return

    # Ordenar de mayor a menor
    conteo = conteo.sort_values("Cantidad", ascending=True)

    fig = px.bar(
        conteo,
        x="Cantidad",
        y="Categoria",
        orientation="h",
        text="Cantidad",
        color="Cantidad",
        color_continuous_scale=[
            ROSA_CLARO,
            ROSA_MEDIO,
            ROSA_OSCURO
        ]
    )

    fig.update_traces(
        textposition="outside",
        marker_line_width=0,
        hovertemplate="<b>%{y}</b><br>Estudiantes: %{x:,}<extra></extra>"
    )

    fig.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Cantidad de estudiantes",
        yaxis_title="",
        showlegend=False
    )

    fig = estilo_grafico(fig, titulo)

    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False}
    )


def grafico_dona(data, columna, titulo):

    conteo = generar_conteo(data, columna)

    if conteo.empty:
        st.info("No hay información disponible para esta selección.")
        return

    fig = px.pie(
        conteo,
        names="Categoria",
        values="Cantidad",
        hole=0.62,
        color_discrete_sequence=PALETA
    )

    fig.update_traces(
        textinfo="percent+label",
        textposition="outside",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Estudiantes: %{value:,}<br>"
            "Participación: %{percent}<extra></extra>"
        ),
        marker=dict(
            line=dict(color="white", width=3)
        )
    )

    fig.update_layout(
        showlegend=True,
        legend_title_text="Categorías",
        annotations=[
            dict(
                text=f"{conteo['Cantidad'].sum():,}<br>Estudiantes",
                x=0.5,
                y=0.5,
                font=dict(size=19, color=ROSA_OSCURO),
                showarrow=False
            )
        ]
    )

    fig = estilo_grafico(fig, titulo)

    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False}
    )


# ==========================================
# 8. FRASES ALEATORIAS POR CATEGORÍA
# ==========================================

frases = {

    "tipo": [
        "Cada inscripción representa una nueva oportunidad para construir un futuro.",
        "La educación comienza con la decisión de dar el primer paso.",
        "Conocer los tipos de inscripción permite comprender mejor el acceso a la educación.",
        "Cada estudiante forma parte de una comunidad que aprende y crece."
    ],

    "programa": [
        "Cada programa académico abre caminos hacia nuevos conocimientos y oportunidades.",
        "La diversidad de programas fortalece la formación profesional.",
        "Elegir una carrera es comenzar a construir un proyecto de vida.",
        "El conocimiento transforma ideas en oportunidades."
    ],

    "sexo": [
        "La educación es un espacio de oportunidades para todas las personas.",
        "La diversidad fortalece nuestra comunidad académica.",
        "La inclusión y la igualdad enriquecen los espacios de formación.",
        "Cada persona aporta una perspectiva valiosa al aprendizaje."
    ]
}


def mostrar_frase(categoria):

    frase = random.choice(frases[categoria])

    st.markdown(
        f"""
        <div class="frase-card">
            ✨ {frase}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 9. PESTAÑAS DE ANÁLISIS
# ==========================================

tab1, tab2, tab3 = st.tabs([
    "📌 Tipo de inscripción",
    "🎓 Programas académicos",
    "👥 Sexo biológico"
])


# PESTAÑA 1
with tab1:

    st.subheader("Análisis por tipo de inscripción")

    mostrar_frase("tipo")

    col1, col2 = st.columns([1.5, 1])

    with col1:
        grafico_barras(
            df_filtrado,
            "TIPO INSCRIPCION",
            "Distribución de estudiantes por inscripción"
        )

    with col2:
        grafico_dona(
            df_filtrado,
            "TIPO INSCRIPCION",
            "Participación por tipo de inscripción"
        )


# PESTAÑA 2
with tab2:

    st.subheader("Análisis por programas académicos")

    mostrar_frase("programa")

    grafico_barras(
        df_filtrado,
        "PROGRAMA",
        "Cantidad de estudiantes por programa"
    )


# PESTAÑA 3
with tab3:

    st.subheader("Análisis por sexo biológico")

    mostrar_frase("sexo")

    col1, col2 = st.columns(2)

    with col1:
        grafico_dona(
            df_filtrado,
            "SEXO BIOLOGICO",
            "Distribución porcentual"
        )

    with col2:
        grafico_barras(
            df_filtrado,
            "SEXO BIOLOGICO",
            "Cantidad de estudiantes"
        )


# ==========================================
# 10. TABLA DE DATOS OCULTA
# ==========================================

with st.expander("📋 Consultar tabla de datos"):

    st.write(
        f"Se encontraron {len(df_filtrado):,} registros "
        "con los filtros seleccionados."
    )

    st.dataframe(
        df_filtrado,
        width="stretch",
        hide_index=True
    )

# ==========================================
# 11. PIE DE PÁGINA
# ==========================================

st.markdown(
    f"""
    <hr>
    <div style="
        text-align:center;
        color:{ROSA_OSCURO};
        padding:15px;
        font-size:13px;
    ">
        Dashboard de estudiantes matriculados |
        Análisis de datos con Python, Pandas y Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
