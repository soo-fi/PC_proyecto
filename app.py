# python3 -m venv .venv
# pip install Streamlit
# pip install streamlit_option_menu
# pip install streamlit.components.v1
# python -m streamlit hello
# python -m streamlit run app.py
# python -m pip install openpyxl
import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components

import pandas as pd
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Grenze:ital,wght@0,100..900;1,100..900&family=IM+Fell+French+Canon+SC&family=Libre+Baskerville:ital,wght@0,400..700;1,400..700&display=swap');

    html, body, [class*="css"], h1, h2, h3, p, div, span {
        font-family: 'Libre Baskerville', monospace !important;
    }
    .st-key-card_keiko {
        background-color: #E85D04;
        border-radius: 12px;
    }
    .st-key-card_keiko [data-testid="stMetricLabel"],
    .st-key-card_keiko [data-testid="stMetricValue"] {
        color: white !important;
    }
    .st-key-card_sanchez {
        background-color: #2E7D32;
        border-radius: 12px;
    }
    .st-key-card_sanchez [data-testid="stMetricLabel"],
    .st-key-card_sanchez [data-testid="stMetricValue"] {
        color: white !important;
    }
    .st-key-card_corpus { 
        background-color: white;
        border: 1.5px solid #B5AFA2;
        border-radius: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# =============================================================================
# 1. CONFIGURACIÓN INICIAL DE LA PÁGINA
# =============================================================================
st.set_page_config(
    page_title="Análisis discursivo: Segunda Vuelta Perú 2026",
    page_icon="🇵🇪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Estilos CSS personalizados
st.markdown("""
    <style>
    main-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: #1E293B;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.8rem;
        color: #475569;
        margin-bottom: 1.8rem;
    }
    .interpretacion-box {
        background-color: #F8FAFC;
        border-left: 4px solid #334155;
        padding: 1rem 1.2rem;
        border-radius: 6px;
        margin-top: 1.5rem;
        margin-bottom: 0.95rem;
        color: #1E293B;
        font-size: 1.0rem;
    }
    div[class*="st-key-col_card_"] [data-testid="stImage"] img {
        height: 120px !important;
        width: 100% !important;
        object-fit: cover !important;
        object-position: top center !important;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# =============================================================================
# 2. CARGA DE BASE DE DATOS DE ARTÍCULOS Y COLUMNISTAS
# =============================================================================
def cargar_datos():
    df_articulos = pd.read_excel("base_de_datos.xlsx").fillna("")
    # Formatear fecha para eliminar "00:00:00"
    df_articulos["fecha"] = df_articulos.loc[:, "fecha"].astype(str).str.slice(0, 10)
    return df_articulos

df_articulos = cargar_datos()


# Contar artículos por diario usando .loc
total_art = len(df_articulos)
cant_peru21 = len(df_articulos.loc[df_articulos.loc[:, "diario"] == "Perú21", :])
cant_larep = len(df_articulos.loc[df_articulos.loc[:, "diario"] == "La República", :])

# =============================================================================
# 3. PORTADA / HERO SECTION (CON FOTOS DE LOS CANDIDATOS)
# =============================================================================
st.markdown('<h1 class="main-title" style="text-align: center; font-size: 3.5rem;"> Prensa y polarización: el discurso de opinión en la segunda vuelta Perú 2026 </h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Análisis computacional de los artículos de opinión publicados por los diarios Perú21 y La República sobre los candidatos presidenciales Keiko Fujimori y Roberto Sánchez en las tres semanas previas a la segunda vuelta presidencial 2026 .</p>', unsafe_allow_html=True)

col_keiko, col_corpus, col_sanchez = st.columns([1.2, 1.4, 1.2])

# --- BLOQUE IZQUIERDO: KEIKO FUJIMORI ---
with col_keiko:  
    with st.container(border=True, key="card_keiko"):
        c_foto_k, c_info_k = st.columns([1, 1.3])
        with c_foto_k:
            st.image("assets/foto_keiko.png", use_container_width=True)
        with c_info_k:
            st.metric(label="Keiko Fujimori", value="50,135%", delta="Votos-Segunda vuelta")

# --- BLOQUE CENTRAL: RESUMEN DE ARTÍCULOS Y ORACIONES ---
with col_corpus:
    with st.container(border=True, key="card_corpus"):
        c_art, c_ora = st.columns(2)
        with c_art:
            st.metric(
                label="Artículos analizados",
                value=total_art,
                delta=f"P21: {cant_peru21} | LR: {cant_larep}"
            )
        with c_ora:
            st.metric(
                label="Oraciones analizadas",
                value="264",  # <--- PON AQUÍ LA SUMA TOTAL DE ORACIONES DE AMBOS DIARIOS
                delta="P21: 114 | LR: 150 " # <--- COMPLETA CON LOS DE LA REPÚBLICA
            )

# --- BLOQUE DERECHO: ROBERTO SÁNCHEZ ---
#with col_sanchez:
    #with st.container(border=True):
        #c_foto_s, c_info_s = st.columns([1, 1.3])
        #with c_foto_s:
            #st.image("assets/foto_sanchez.png", use_container_width=True)  # <--- FOTO DE SÁNCHEZ
        #with c_info_s:
            #st.metric(label="Roberto Sánchez", value="49,641%", delta="Votos-Segunda vuelta")
with col_sanchez:
    with st.container(border=True, key="card_sanchez"):
        c_foto_s, c_info_s = st.columns([1, 1.3])
        with c_foto_s:
            st.image("assets/foto_sanchez.png", use_container_width=True)
        with c_info_s:
            st.metric(label="Roberto Sánchez", value="49,641%", delta="Votos-Segunda vuelta")

st.divider()
# =============================================================================
# 4. NAVEGACIÓN PRINCIPAL POR PESTAÑAS
# =============================================================================
tab_contexto, tab_nubes, tab_pastel, tab_mapa, tab_metodologia = st.tabs([
    "📰 1. Contexto y corpus",
    "☁️ 2. Análisis léxico",
    "📊 3. Análisis de sentimientos",
    "🗺️ 4. Mapa electoral",
    "⚙️ 5. Metodología y conclusiones"
])

# -----------------------------------------------------------------------------
# PESTAÑA 1: CONTEXTO, PERFIL DE DIARIOS (LOGOS + DUEÑOS) Y BASE DE DATOS
# -----------------------------------------------------------------------------
with tab_contexto:
    st.header("**Presentación de la investigación**")
    st.write("""
    Esta investigación analiza cómo dos de los principales diarios de circulación nacional en el Perú construyeron 
    la narrativa pública en torno a **Keiko Fujimori** y **Roberto Sánchez** durante la segunda vuelta presidencial de 2026.
    """)

    st.subheader("Perfil de los diarios analizados")
    st.markdown(
            """
            <style>
            .st-key-card_peru21, .st-key-card_larepublica {
                padding: 25px 40px !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
    
    col_d1, col_d2 = st.columns(2)

    with col_d1:
        with st.container(border=True, key="card_peru21"):
            # Fila superior: 3 subcolumnas para centrar el logo
            _, col_logo1, _ = st.columns([1, 2, 1])
            with col_logo1:
                st.image("assets/logo_peru21.png", use_container_width=True)
            
            st.divider()
            
            col_dueno1_foto, col_dueno1_info = st.columns([2, 2])
            with col_dueno1_foto:
                st.image(
                    "assets/dueno_peru21.png",
                    width=250,
                    caption="Directora general: Cecilia Valenzuela"
                )
            with col_dueno1_info:
                st.markdown("**Grupo propietario:**")
                st.write("Media Chirimoya S.A.C. - Propiedad de la periodista Cecilia Valenzuela y su esposo Alfredo Torres")
            
            st.markdown(""" 
            * **Línea editorial:** enfoque conservador y opositor frente a la izquierda política peruana. Tras el cambio de directorio, ha señalado que busca dirigirse a un público lector de "élites" informadas.
            * **Historia política:** fundado en el 2002 por Bernardo Boca Rey, Perú21 fue parte del grupo El Comercio hasta su venta en 2023 a Media Chirimoya S.A.C. El diario realizó un seguimiento a la transición democrática en el año 2000 y continuó observando los gobiernos posteriores.
            """)
            
            st.link_button("🌐 Visitar sitio web de Perú21", "https://peru21.pe/quienes-somos/", use_container_width=True)

    # --- TARJETA DIARIO 2: LA REPÚBLICA ---
    with col_d2:
        with st.container(border=True, key="card_larepublica"):
            # Fila superior: 3 subcolumnas para centrar el logo
            _, col_logo2, _ = st.columns([0.5, 3, 0.5])
            with col_logo2:
                st.image("assets/logo_larepublica.png", use_container_width=True)
            
            st.divider()
            
            col_dueno2_foto, col_dueno2_info = st.columns([2,2])
            with col_dueno2_foto:
                st.image(
                    "assets/dueno_larepublica.png",
                    width=250,
                    caption="Director General: Gustavo Mohme Seminario"
                )
            with col_dueno2_info:
                st.markdown("**Grupo propietario:**")
                st.write("Grupo La República Publicaciones - Propiedad de la familia Mohme Seminario")
            
            st.markdown("""
            * **Línea editorial:** enfoque progresista. Se identifica con la defensa de los derechos humanos, la democracia y la justicia social.
            * **Historia política:** fundado en 1981 por Gustavo Mohme Llona, La República nació poco después de la transición democrática en el Perú (1980). Desde entonces, ha mantenido una postura crítica frente a los gobiernos de turno y partidos conervadores. Actuó como opositor al gobierno de Fujimori (padre) y hasta la fecha es crítico del fujimorismo.
            """)
            
            st.link_button("🌐 Visitar sitio web de La República", "https://larepublica.pe/politicas-y-estandares#estructura-empresarial-y-fundacion", use_container_width=True)
    st.divider()
# =========================================================================
# BLOQUE A: EXPLORACIÓN VISUAL POR DIARIO (GALERÍA DE COLUMNISTAS)
# =========================================================================
    st.subheader("🖼️ Galería de columnistas por diario")
    diario_galeria = st.selectbox(
        "Selecciona un diario para ver a sus columnistas:",
        ["Perú21", "La República"],
        key="select_diario_galeria"
        )
            
    if diario_galeria != "-- Selecciona un diario --":
        df_diario = df_articulos.loc[df_articulos.loc[:, "diario"] == diario_galeria, :].copy()
                    
        # Construir diccionario único de {autor_individual: foto_individual}
        autores_diario = {}
        for _, row in df_diario.iterrows():
            lista_autores = [a.strip() for a in str(row.loc["autor"]).split("|")]
            lista_fotos = [f.strip() for f in str(row.get("foto_url", "")).split("|")]
                        
            for i, nombre_autor in enumerate(lista_autores):
                if nombre_autor != "" and nombre_autor not in autores_diario:
                    foto = lista_fotos[i] if i < len(lista_fotos) and lista_fotos[i] != "" else "https://via.placeholder.com/100?text=Autor"
                    autores_diario[nombre_autor] = foto
            
        st.markdown(f"**Columnistas de {diario_galeria} ({len(autores_diario)}):**")
                  
        # Mostrar fotos en cuadrícula de 7 columnas
        cols_gal = st.columns(6)
        for idx, (nombre, foto) in enumerate(sorted(autores_diario.items())):
            with cols_gal[idx % 6]:
                with st.container(border=True, key=f"col_card_{idx}"):
                    st.image(foto, use_container_width=True)
                    st.markdown(f"**{nombre}**")
    else:
        st.caption("Elige un diario en el menú superior para desplegar las fotografías de todos sus columnistas.")
            
    st.divider()
            
    # =========================================================================
    # BLOQUE B: BUSCADOR POR AUTOR (FOTO DEL AUTOR + SUS ARTÍCULOS)
    # =========================================================================
    st.subheader("🔎 Buscador de artículos por columnista")
            
    # Mapear cada autor individual con su foto en todo el corpus
    mapa_fotos_autores = {}
    for _, row in df_articulos.iterrows():
        lista_autores = [a.strip() for a in str(row.loc["autor"]).split("|")]
        lista_fotos = [f.strip() for f in str(row.get("foto_url", "")).split("|")]
        for i, nombre_autor in enumerate(lista_autores):
            if nombre_autor != "" and nombre_autor not in mapa_fotos_autores:
                foto = lista_fotos[i] if i < len(lista_fotos) and lista_fotos[i] != "" else "https://via.placeholder.com/120?text=Autor"
                mapa_fotos_autores[nombre_autor] = foto
            
    todos_autores = sorted(list(mapa_fotos_autores.keys()))
            
    autor_sel = st.selectbox(
        "Selecciona o escribe el nombre de un columnista:",
        ["-- Selecciona un columnista --"] + todos_autores,
        key="select_autor_busqueda"
    )
            
    if autor_sel != "-- Selecciona un columnista --":
        df_autor = df_articulos.loc[
           df_articulos.loc[:, "autor"].str.contains(autor_sel, case=False, na=False), :
        ].copy()
            
        # Dividir en dos columnas: Izquierda (Foto del autor) | Derecha (Sus artículos)
        col_perfil, col_lista_art = st.columns([1, 3.5])
            
        with col_perfil:
            with st.container(border=True):
                st.image(mapa_fotos_autores[autor_sel], use_container_width=True)
                st.markdown(f"### {autor_sel}")
                st.caption(f"Total de columnas: {len(df_autor)}")
            
        with col_lista_art:
            st.markdown(f"**Artículos publicados por {autor_sel}:**")
            st.dataframe(
                df_autor.loc[:, ["fecha", "diario", "título", "url"]],
                column_config={
                    "fecha": "Fecha",
                    "diario": "Diario",
                    "título": "Título del Artículo",
                    "url": st.column_config.LinkColumn("Enlace", display_text="Leer artículo 🔗")
                },
                   use_container_width=True,
                   hide_index=True
            )
    else:
        st.caption("Selecciona o escribe el nombre de un columnista para ver su fotografía junto con el listado de sus artículos.")

# -----------------------------------------------------------------------------
# PESTAÑA 2: LAS 4 NUBES DE PALABRAS + FOTOS DE CANDIDATOS + INTERPRETACIONES
# -----------------------------------------------------------------------------
with tab_nubes: 
    st.header("Nubes de palabras")

    vista_nubes = st.radio(
        label="Selecciona el nivel de análisis:",
        options=[
            "🌐 Panorama general por diario",
            "🟠 Keiko Fujimori",
            "🟢 Roberto Sánchez"
        ],
        horizontal=True,
        key="selector_vista_nubes"
    )

    st.divider()
    
# --- SUB-PESTAÑA 1: PANORAMA GENERAL DE AMBOS DIARIOS ---
    if vista_nubes == "🌐 Panorama general por diario":
            st.markdown("### Palabras más repetidas en los artículos de opinión por periódico")
            st.caption(
                "Las nubes de palabras muestran el universo léxico general de las columnas de opinión analizadas. "
                "Esto permite identificar qué candidatura concentra mayor atención en la agenda de cada diario."
            )
    
            col_p21, col_lr = st.columns(2, gap="large")
    
            # --- TARJETA 1: PERÚ21 ---
            with col_p21:
                with st.container(border=True):
                    st.markdown("#### 🔷 Perú21")
                    st.image(
                        "assets/nube_peru21.png",
                        caption="Columnas de Perú21 (2026)",
                        use_container_width=True
                    )
    
                    # Indicadores de visibilidad (ajusta los valores según tus conteos exactos)
                    m1, m2 = st.columns(2)
                    m1.metric(label="Menciones a Keiko", value="36 oraciones")
                    m2.metric(label="Menciones a Sánchez", value="90 oraciones")

                    st.info(
                        "**Foco editorial:** En Perú21 se observa una marcada asimetría en la atención mediática. "
                        "**Roberto Sánchez** domina el centro del debate con más del doble de menciones que "
                        "**Keiko Fujimori**, lo que refleja una agenda de opinión enfocada prioritariamente en el "
                        "el candidato de Juntos Por el Perú. Junto a ello, predominan menciones relativas al gobierno, "
                        "el debate presidencial, las elecciones y personajes políticos."
                    )
    
            # --- TARJETA 2: LA REPÚBLICA ---
            with col_lr:
                with st.container(border=True):
                    st.markdown("#### ♦️ La República")
                    st.image(
                        "assets/nube_larepublica.png",
                        caption="Columnas de La República (2026)",
                        use_container_width=True
                    )
    
                    # Indicadores de visibilidad (reemplaza 'XX' con tus conteos reales de La República)
                    m3, m4 = st.columns(2)
                    m3.metric(label="Menciones a Keiko", value="45 oraciones")
                    m4.metric(label="Menciones a Sánchez", value="114 oraciones")
                    
    
                    st.info(
                        "**Foco editorial:** De modo similar a Perú21, en La República " 
                        "**Roberto Sánchez** concentra más del doble de menciones que su contrincante **Keiko Fujimori**, " 
                        "siendo el foco de la atención editorial previo a la segunda vuelta. Asimismo, se observan términos "
                        "vinculados a la segunda vuelta electoral, al gobierno y figuras políticas asociadas a los candidatos." 
                    )               
                
        
    # 2. VENTANAS: KEIKO FUJIMORI
    elif vista_nubes == "🟠 Keiko Fujimori":
        # Pega aquí (con 8 espacios de sangría) el código que ya tienes para las nubes de Keiko
        # Encabezado visual de Keiko Fujimori
        head_k1, head_k2 = st.columns([1, 7])
        with head_k1:
            st.image("assets/foto_keiko.png", width=150)  # FOTO DE KEIKO
        with head_k2:
            st.subheader("Candidata: Keiko Fujimori")
            st.caption("Comparativa de términos más frecuentes asociados a su candidatura en la prensa escrita.")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🔷 Perú21")
            st.image("assets/nube_keiko_peru21.png", use_container_width=True)  # INGRESAR GRÁFICO 1
            st.markdown("""
                <div class="interpretacion-box" style="text-align: justify;">
                <b>Interpretación:</b> El gráfico muestra las palabras más frecuentes en las oraciones que mencionan a Keiko Fujimori en los artículos de opinión de Perú21. La palabra que más se repite es "Keiko", seguido de Sánchez, quien era su contrincante en la segunda vuelta presidencial 2026. Asimismo, otra término protagonista es "Castillo", a quien mencionan para recordar y comparar el panorama político del momento con las elecciones presidenciales de 2022, donde Keiko Fujimori y Pedro Castillo se enfrentaron. Las menciones a Keiko también van acompañadas de los términos relativos a las elecciones y al debate presidencial. Otras palabras a resaltar son "chancona", "poderosa","deber", "patriótico", "solucionar" y "mejor", pues en varias ocasiones Perú21 pidió explícitamente votar por la candidata. Además, se observa el uso de términos peyorativos como "acartonada" e insultos. 
                </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("#### ♦️ La República")
            st.image("assets/nube_keiko_larepublica.png", use_container_width=True)  # INGRESAR GRÁFICO 2
            st.markdown("""
                <div class="interpretacion-box" style="text-align: justify;">
                <b>Interpretación:</b> En el gráfico podemos observar las palabras más repetidas en las oraciones que mencionan a Keiko Fujimori en los artículos de opinión de La República. Se observa la natural predominancia del nombre "Keiko", acompañado de "Sánchez", ya que se los suele comparar como finalistas para la presidencia. Otra palabra repetida es "padre", relacionando al ex-presidente del Perú con su hija que se encontraba postulando al mismo cargo. La economía también fue un aspecto protagonista, así como términos relativos a la campaña presidencial, el debate y las elecciones. La palabra "congreso" se vincula a los cuestionamientos de obstruccionismo político de Fuerza Popular en el congreso desde el año 2016. 
                </div>
            """, unsafe_allow_html=True)

        pass

    # 3. VENTANAS: ROBERTO SÁNCHEZ
    elif vista_nubes == "🟢 Roberto Sánchez":
        # Pega aquí (con 8 espacios de sangría) el código que ya tienes para las nubes de Sánchez
        # Encabezado visual de Roberto Sánchez
        head_s1, head_s2 = st.columns([1, 7])
        with head_s1:
            st.image("assets/foto_sanchez.png", width=150)  # FOTO DE SÁNCHEZ
        with head_s2:
            st.subheader("Candidato: Roberto Sánchez")
            st.caption("Comparativa de términos más frecuentes asociados a su candidatura en la prensa escrita.")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🔷 Perú21")
            st.image("assets/nube_sanchez_peru21.png", use_container_width=True)  # GRÁFICO 3
            st.markdown("""
                <div class="interpretacion-box" style="text-align: justify;">
                <b>Interpretación:</b> El gráfico muestra las palabras más frecuentes en torno a las menciones a Roberto Sánchez en los artículos de opinión de Perú21. Acompañando a Sánchez se observa la palabra "Keiko", como su contrincante electoral, pero aún con más frecuencia se repiten las menciones a "Castillo" y "Antauro", personajes de la izquierda peruana vinculados con el candidato. Esto se relaciona con los términos "pacto", "aliados" o "plan". También se observan menciones a Pedro "Francke" y Fernando Cuadros "Luque", antiguos ministros del gobierno de Castillo y miembros del equipo técnico económico de Sánchez. También cabe resaltar el uso de "infierno", "rojazo" y "fantoche" para referirse a esta candidatura. 
                </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("#### ♦️ La República")
            st.image("assets/nube_sanchez_larepublica.png", use_container_width=True)  # GRÁFICO 4
            st.markdown("""
                <div class="interpretacion-box" style="text-align: justify;">
                <b>Interpretación:</b> En el gráfico podemos observar las palabras que se más se repiten en las oraciones que mencionan a Roberto Sánchez en las columnas de opinión de La República. La palabra más repetida es la palabra "Sánchez", seguido de "Castillo". Ambos personajes se relacionaban porque durante su campaña electoral, Sánchez se presentó como seguidor y defensor del ex-presidente Pedro Castillo. Otra palabra que se repite es "Antauro", esto por la pólemica conexión entre Roberto Sánchez con el ex-militar Antauro Humala, conocido por liderar el "andahuaylazo". Se señala a Sánchez con la palabra "izquierda", su orientación política, y otros términos como "problemas" o "etnocentrismo". Otro personaje que aparece es López-Aliaga, ex-alcalde de Lima que también se había postulado a la presidencia.                
                </div>
            """, unsafe_allow_html=True)
        pass
# -----------------------------------------------------------------------------
# PESTAÑA 3: LOS 4 GRÁFICOS DE PASTEL + INTERPRETACIONES
# -----------------------------------------------------------------------------
with tab_pastel:
    st.header("Tono editorial hacia cada candidato")

    st.subheader("🔷 Perú21")
    f1_col1, f1_col2 = st.columns(2)
    with f1_col1:
        st.markdown("**Sentimientos hacia Keiko Fujimori (Perú21)**")
        st.image("assets/pastel_keiko_peru21.png", use_container_width=True)  # GRÁFICO 5
        st.markdown("""
            <div class="interpretacion-box" style="text-align: justify;">
            <b>Interpretación:</b> El analizador de sentimientos arrojó que en las menciones a Keiko Fujimori en Perú21 predominan sentimientos negativos con un 63.9%. El segundo tono más usado fue el neutral, mientras que los sentimientos positivos solo suben al 2.8%. A partir de ello, podemos identificar que en los artículos de opinión analizados se utiliza un tono principalmente neutro o negativo hacia la candidata.
            </div>
        """, unsafe_allow_html=True)

    with f1_col2:
        st.markdown("**Sentimientos hacia Roberto Sánchez (Perú21)**")
        st.image("assets/pastel_sanchez_peru21.png", use_container_width=True)  # GRÁFICO 6
        st.markdown("""
            <div class="interpretacion-box" style="text-align: justify;">
            <b>Interpretación:</b> En el gráfico se puede observar que en las menciones de Roberto Sánchez en Perú21 se usa un tono mayoritariamente negativo, con más del 70% de ocasiones. Esto supone una diferencia de 9.4% en relación al porcentaje negativo obtenido por Keiko, lo que deja ver una mayor crítica al candidato. Sin embargo, obtiene una diferencia sobre Keiko de 2.8% más de sentimientos positivos. Por último, el porcentaje neutro en Sánchez es algo mayor, llegando al 21.1%, a diferencia de Keiko que obtuvo un 33.3%.
            </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("♦️ La República")
    f2_col1, f2_col2 = st.columns(2)
    with f2_col1:
        st.markdown("**Sentimientos hacia Keiko Fujimori (La República)**")
        st.image("assets/pastel_keiko_larepublica.png", use_container_width=True)  # GRÁFICO 7
        st.markdown("""
            <div class="interpretacion-box" style="text-align: justify;">
            <b>Interpretación:</b> El gráfico muestra que en las oraciones en donde se mencionan Keiko Fujimori en La República hay una marcada tendencia de referirse a ella de modo neutral y negativo, los cuales representan un porcentaje de 46.7% cada uno. Por otro lado, los sentimientos identificados como positivos solo se muestran en un 6.7%, más que el porcentaje en Perú21 (2.8%). Los resultados de este análisis pueden explicarse por el historial antifujimorista de La República. 
            </div>
        """, unsafe_allow_html=True)

    with f2_col2:
        st.markdown("**Sentimientos hacia Roberto Sánchez (La República)**")
        st.image("assets/pastel_sanchez_larepublica.png", use_container_width=True)  # GRÁFICO 8
        st.markdown("""
            <div class="interpretacion-box" style="text-align: justify;">
            <b>Interpretación:</b> Este gráfico se muestra diferente ante los demás debido a que no se identificó algún sentimiento positivo en las oraciones en donde se menciona a Roberto Sánchez en La República. Los sentimientos negativos alcanzan el 65.8%, mientras que los sentimientos neutrales alcanzan el 34.2%. Este gráfico también muestra que los sentimientos negativos se concentraron en mayor medida en Roberto Sánchez, con más del 60%, que en Keiko Fujimori (46.7%) en este diario.
            </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PESTAÑA 4: MAPA DE DISTRIBUCIÓN DE VOTOS + INTERPRETACIÓN
# -----------------------------------------------------------------------------
with tab_mapa:
    st.header("Distribución de votos en la segunda vuelta — Perú 2026")
    col_mapa, col_texto_mapa = st.columns([3, 2])

    with col_mapa:
        # 1. Abre y lee tu archivo HTML (asegúrate de usar encoding="utf-8" para las tildes)
        with open("assets/mapa_votos_peru.html", "r", encoding="utf-8") as f:  # <--- AQUÍ INGRESAS TU MAPA HTML
            codigo_html_mapa = f.read()
        
        # 2. Muestra el mapa interactivo en la web (ajusta 'height' según el alto de tu mapa)
        st.components.v1.html(codigo_html_mapa, height=550, scrolling=False)

    with col_texto_mapa:
        st.subheader("Interpretación territorial y mediática")
        st.markdown("""
            <div class="interpretacion-box" style="text-align: justify;">
            <b>Análisis de resultados:</b><br><br>
            El mapa muestra las regiones en donde ganó Keiko Fujimori y Roberto Sánchez. La lideresa de Fuerza Popular logró una victoria en 9 de 25 regiones en el Perú, mientras que el lider de Juntos por el Perú logró una victoria en 16 regiones. Podemos observar que la tendencia se divide así: Keiko Fujimori triunfó sobre todo en regiones del Norte, en Lima e Ica, Roberto Sánchez obtuvo el apoyo de regiones del Centro y Sur del Perú especialmente. Si solo se contabilizará los votos del Perú, el ganador habría sido Roberto Sánchez, sin embargo, Keiko Fujimori salió ganadora de las elecciones presidenciales 2026 gracias a los votos de los peruanos en el extranjero.
            </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PESTAÑA 5: METODOLOGÍA Y CONCLUSIONES
# -----------------------------------------------------------------------------
with tab_metodologia:
    st.header("Metodología de trabajo y síntesis")
    col_met1, col_met2 = st.columns(2)
    with col_met1:
        st.subheader("Flujo de procesamiento (Python)")
        st.markdown("""
            <ul>
                <li><b>Corpus:</b> Artículos de opinión extraídos de Perú21  y La República.
                <li><b>Depuración y segmentación:</b> Limpieza de texto, eliminación de stopwords y extracción de oraciones por candidato.
                <li><b>Modelado de sentimientos:</b> Clasificación mediante <code>pysentimiento</code> (<code>POS</code>, <code>NEG</code>, <code>NEU</code>).
                <li><b>Visualización:</b> Nubes de palabras, gráficos de proporción y mapa electoral.
            </ul>
        </div>
        """, unsafe_allow_html=True)
    with col_met2:
        st.subheader("Conclusiones principales")
        st.markdown("""
            <ul>
                <li>Se observa que las columnas de opinión de los dos diarios analizados se refieren a cada candidato de modo diferenciado. Ambos candidatos recibieron críticas por parte de los diarios; sin embargo, Roberto Sánchez fue indiscutiblemente el foco de los cuestionamientos con más del doble de menciones que su rival Keiko Fujimori. 
                <li>Las nubes de palabras nos permiten observar las asociaciones que cada diario establecía entre los candidatos y otras figuras de la política, lo que muestra la influencia del entorno y antecedentes del candidato para evaluar su postulación actual. Asimismo, se observa el uso de términos relacionados a la economía, gobierno y elecciones, cuestiones que fueron la principal preocupación del electorado peruano y analistas políticos en ese momento. 
                <li>Las nubes de palabras también pusieron en evidencia el lenguaje y vocabulario que utiliza cada diario para dirigirse a sus lectores: por un lado, Perú21 permite el uso de un lenguaje más informal e incluso vulgar con el uso de insultos. Por otro lado, La República mantuvo un tono crítico pero guardando la formalidad.
                <li>A través de los gráficos de pastel podemos observar la concentración de sentimientos negativos hacia Roberto Sánchez en ambos diarios, aunque con leves distancias: en Perú21 la diferencia de sentimientos negativos entre los candidatos es pequeña (cerca del 10%), mientras que en La República es más notoria (aldedor del 20%).
                <li>El análisis realizado permitió identificar que tanto Perú21 como La República mantuvieron un sesgo político e ideológico en sus cuestionamientos hacia los candidatos, lo que se reflejó en sus artículos de opinión publicados previo a la segunda vuelta electoral. La mayor concentración de las críticas en Roberto Sánchez indicaría a una intención de los diarios de proteger sus intereses empresariales con Keiko Fujimori como apuesta económica más segura.
                <li>Finalmente, trabajar con discursos y corpus de textos resulta útil, sobre todo en las comunicaciones, para obtener evidencia empírica y sistematizada de las narrativas e intereses en disputa en el espacio mediático.
            </ul>
        </div>
        """, unsafe_allow_html=True)
