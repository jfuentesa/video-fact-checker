import streamlit as st
import json
import os

# Importamos TU pipeline desde tu archivo main.py
from main import run_pipeline 

# Configuración de la página
st.set_page_config(page_title="Fact-Checker AI", page_icon="🕵️‍♂️", layout="wide")

st.title("🕵️‍♂️ Sistema Automático de Fact-Checking en Video")
st.markdown("Analiza las afirmaciones de un video y compáralas con tu base de datos mediante IA.")
st.divider()

# --- INICIALIZAMOS LA MEMORIA DEL TIEMPO DEL VIDEO ---
if 'video_start_time' not in st.session_state:
    st.session_state.video_start_time = 0

# Layout en dos columnas
col1, col2 = st.columns([1, 1])

with col1:
    st.header("1️⃣ Video y Contexto")
    
    # --- NOVEDAD 1: SUBIDA DE VIDEO DINÁMICA ---
    archivo_subido = st.file_uploader("📥 Arrastra o sube aquí tu video (MP4)", type=["mp4", "mov", "avi"])
    ruta_video = "video/video.mp4"
    
    # Si el usuario sube un archivo, lo guardamos machacando el anterior
    if archivo_subido is not None:
        os.makedirs("video", exist_ok=True)
        with open(ruta_video, "wb") as f:
            f.write(archivo_subido.read())
        # Reseteamos el contador de tiempo al subir un video nuevo
        st.session_state.video_start_time = 0
        st.success("¡Video cargado y listo para analizar!")
    
    # Mostrar el video actual (AHORA OBEDECE A LA MEMORIA DE TIEMPO)
    if os.path.exists(ruta_video):
        st.video(ruta_video, start_time=st.session_state.video_start_time)
    else:
        st.info("Sube un video para poder previsualizarlo.")

    st.subheader("📚 Base de Datos (Preprompt)")
    
    # --- MULTISELECT DE ARCHIVOS ---
    os.makedirs("data", exist_ok=True)
    archivos_disponibles = [f for f in os.listdir("data") if f.endswith((".md", ".txt"))]
    
    if not archivos_disponibles:
        st.warning("No hay archivos en la carpeta 'data/'. Por favor, añade documentos de contexto.")
        archivos_seleccionados = []
    else:
        # Inicializamos en session_state si no existe, con todos marcados por defecto
        if "selected_files" not in st.session_state:
            st.session_state["selected_files"] = archivos_disponibles
            
        def select_all():
            st.session_state["selected_files"] = archivos_disponibles
            
        def deselect_all():
            st.session_state["selected_files"] = []

        # Botones para marcar o desmarcar rápidamente
        col_btn1, col_btn2, _ = st.columns([1.2, 1.2, 3])
        with col_btn1:
            st.button("✅ Seleccionar todos", on_click=select_all, use_container_width=True)
        with col_btn2:
            st.button("❌ Quitar todos", on_click=deselect_all, use_container_width=True)
            
        archivos_seleccionados = st.multiselect(
            "Archivos de contexto para este análisis:", 
            options=archivos_disponibles, 
            default=st.session_state["selected_files"],
            key="selected_files"
        )
    
    # Leer y concatenar los archivos seleccionados
    db_content = ""
    for ar in archivos_seleccionados:
        ruta_ar = os.path.join("data", ar)
        with open(ruta_ar, "r", encoding="utf-8") as f:
            db_content += f"\n\n--- Fuente: {ar} ---\n\n" + f.read()
            
    db_content = db_content.strip()
    
    # Mostrar el texto y permitir edición en memoria
    nuevo_texto = st.text_area("Revisa o edita el contexto aquí (los cambios manuales aquí afectarán a este análisis pero NO sobreescribirán los archivos):", value=db_content, height=200)

    st.subheader("⚙️ Procesamiento")
    
    # --- NOVEDAD: CONTEXTO DEL VIDEO ---
    contexto_video = st.text_input("Contexto del video, ¿quién habla? ¿sobre qué? Indica también los términos que el reconocimiento de voz no entienda.", placeholder="Ejemplo: Yolanda Díaz y Alberto Núñez Feijoo hablan sobre inmigracion.", help="Al darle a la IA información de quiénes salen, identificará a los 'hablantes' mejor.")
    
    # --- NOVEDAD 2: CHECKBOX PARA SALTAR TRANSCRIPCIÓN ---
    saltar_transcripcion = st.checkbox("⏭️ Saltar transcripción (usar la anterior para ir más rápido)", 
                                       help="Si ya transcribiste este video y solo has cambiado la base de datos, marca esta casilla. Ahorrarás mucho tiempo.")

    if st.button("▶️ Iniciar Análisis", type="primary", use_container_width=True):
        if not os.path.exists(ruta_video) and not saltar_transcripcion:
            st.error("Por favor, sube un video primero.")
        else:
            try:
                with st.spinner("Analizando con Inteligencia Artificial... Esto puede tardar un poco."):
                    run_pipeline(skip_transcription=saltar_transcripcion, contexto_video=contexto_video, texto_db=nuevo_texto)
                
                st.success("¡Análisis completado con éxito!")
                # Reseteamos el tiempo del video y recargamos
                st.session_state.video_start_time = 0
                st.rerun() 
            except Exception as e:
                error_str = str(e)
                import ast
                try:
                    # La API de Google devuelve un string que contiene la representación de un diccionario Python.
                    # Buscamos dónde empieza el diccionario e intentamos extraer solo el "message".
                    dict_start = error_str.find("{")
                    if dict_start != -1:
                        error_dict = ast.literal_eval(error_str[dict_start:])
                        clean_msg = error_dict.get("error", {}).get("message", error_str)
                        st.error(f"⚠️ Error: {clean_msg}")
                    else:
                        st.error(f"Hubo un error al procesar el análisis: {error_str}")
                except Exception:
                    # Si falla el parseo, caemos en mostrar el error completo por si es de otra cosa
                    st.error(f"Hubo un error al procesar el análisis: {error_str}") 

with col2:
    st.header("2️⃣ Informe de Resultados")
    ruta_resultados = "results/final_results.json"
    
    if os.path.exists(ruta_resultados):
        with open(ruta_resultados, "r", encoding="utf-8") as f:
            try:
                resultados = json.load(f)
            except json.JSONDecodeError:
                resultados = []
                
        if not resultados:
            st.info("No hay afirmaciones verificables en el archivo de resultados.")
        else:
            # Dibujar tarjetas de colores según el veredicto
            for index, item in enumerate(resultados):
                inicio = item.get("start", item.get("inicio", 0))
                fin = item.get("end", item.get("fin", 0))
                afirmacion = item.get("affirmation", item.get("afirmacion", ""))
                veredicto = str(item.get("verdict", "")).upper()
                motivo = item.get("reason", "")
                speaker = item.get("speaker", "Desconocido")

                # Contenedor para la tarjeta (permite poner el botón ordenado)
                with st.container(border=True):
                    # Fila para el texto del veredicto y el botón de salto
                    cols_card = st.columns([4, 1])
                    
                    with cols_card[0]:
                        if "CIERTO" in veredicto:
                            st.success(f"✅ **[{inicio}s - {fin}s] {speaker} | CIERTO**\n\n*{afirmacion}*\n\n**Motivo:** {motivo}")
                        elif "FALSO" in veredicto:
                            st.error(f"❌ **[{inicio}s - {fin}s] {speaker} | FALSO**\n\n*{afirmacion}*\n\n**Motivo:** {motivo}")
                        else:
                            st.warning(f"⚠️ **[{inicio}s - {fin}s] {speaker} | NO VALORABLE**\n\n*{afirmacion}*\n\n**Motivo:** {motivo}")
                    
                    with cols_card[1]:
                        # El botón que actualiza la variable de tiempo y recarga la página
                        if st.button(f"⏱️ Ver {inicio}s", key=f"btn_jump_{index}"):
                            st.session_state.video_start_time = int(inicio)
                            st.rerun()
    else:
        st.info("Aún no hay resultados para mostrar. Haz clic en 'Iniciar Análisis' en la columna izquierda.")