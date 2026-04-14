import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# Configuración de la página
st.set_page_config(page_title="San Isidro Abandonado", page_icon="📍", layout="wide")

# --- ENCABEZADO CON LOGO ---
col1, col2 = st.columns([1, 5]) # Divide la pantalla para poner el logo al lado del título
with col1:
    try:
        st.image("logo.png", width=120) # Asegurate de que la imagen se llame así
    except:
        st.write("📍 (Falta el archivo logo.png)")

with col2:
    st.title("San Isidro Abandonado")
    st.markdown("Registrá, visibilizá y medí las deficiencias del espacio público.")

# --- VIDEO TUTORIAL DE INICIO ---
# Usamos un "expander" para que el usuario pueda cerrarlo una vez que ya aprendió a usarlo
with st.expander("🎥 ¿Cómo cargar un reporte? Mirá este breve video", expanded=True):
    st.write("En este video te mostramos lo fácil que es registrar una deficiencia en el mapa.")
    # st.video("aqui_ira_tu_video.mp4") # <- Cuando tengas tu video, lo ponemos acá.
    st.info("⚠️ Acá aparecerá el reproductor de video. Por ahora es un espacio reservado hasta que lo grabemos.")

# --- FORMULARIO DE CARGA (Para el vecino) ---
with st.sidebar:
    st.header("Reportar Deficiencia")
    categoria = st.selectbox("Tipo de problema", 
        ["Bache", "Poste de luz", "Vereda rota", "Contenedor desbordado", "Árbol mal podado", "Obra deficiente", "Otro"])
    foto = st.file_uploader("Subir foto del problema", type=["jpg", "png", "jpeg"])
    descripcion = st.text_area("Breve descripción o dirección exacta")
    
    if st.button("Enviar Reporte", type="primary"):
        st.success("¡Gracias! Reporte registrado exitosamente (Simulado).")

# --- MAPA INTERACTIVO ---
st.subheader("📍 Mapa de Situación")

# Datos simulados para que el mapa no esté vacío (Luego conectaremos la base de datos real)
data = pd.DataFrame({
    'lat': [-34.4746, -34.4700, -34.4820, -34.4650, -34.4850],
    'lon': [-58.5132, -58.5200, -58.5050, -58.5300, -58.4900],
    'tipo': ['Bache', 'Poste de luz', 'Contenedor desbordado', 'Vereda rota', 'Bache']
})

# Centramos el mapa en San Isidro
m = folium.Map(location=[-34.4746, -58.5132], zoom_start=13)

# Dibujamos los puntos en el mapa
for i, row in data.iterrows():
    folium.Marker(
        [row['lat'], row['lon']], 
        popup=f"Problema: {row['tipo']}",
        tooltip=row['tipo'],
        icon=folium.Icon(color="red", icon="info-sign")
    ).add_to(m)

st_folium(m, width=1000, height=500)

# --- PANEL DE ADMINISTRADOR (Estadísticas) ---
st.divider()
if st.checkbox("🔒 Ver Informe Estadístico (Solo Administradores)"):
    st.header("📊 Tablero de Control y Estadísticas")
    colA, colB, colC = st.columns(3)
    
    with colA:
        st.metric(label="Total de Reportes Históricos", value="1,204", delta="+12 esta semana")
    with colB:
        st.metric(label="Problema más frecuente", value="Baches (45%)")
    with colC:
        st.metric(label="Tiempo prom. de resolución", value="Pendiente de datos")
        
    st.subheader("Distribución de deficiencias")
    chart_data = data['tipo'].value_counts()
    st.bar_chart(chart_data)