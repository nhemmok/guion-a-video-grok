import streamlit as st
import re

st.set_page_config(page_title="Guion a Videos con Grok", page_icon="🎥")

st.title("🎥 Guion a Videos con Grok Imagine")

st.markdown("""
**Convierte tu guion en español en videos increíbles usando Grok Imagine.**  
La app divide tu guion en escenas, detecta personajes y genera prompts optimizados para que crees videos consistentes directamente en Grok (grok.com o la app móvil).  
Voces neutras en español, estilos personalizados y máxima calidad.
""")

# Desplegable de estilos
estilo = st.selectbox(
    "Elige el estilo visual",
    [
        "Realista cinematográfico",
        "Animado estilo Pixar",
        "Anime japonés",
        "3D cartoon",
        "Documental profesional",
        "Blanco y negro clásico",
        "Fantasía épica"
    ]
)

estilos_grok = {
    "Realista cinematográfico": "fotorealista, alta calidad, iluminación cinematográfica profesional",
    "Animado estilo Pixar": "animación 3D estilo Pixar, colores vibrantes, expresiones adorables",
    "Anime japonés": "estilo anime japonés detallado, sombreado cel, ojos grandes",
    "3D cartoon": "animación 3D cartoon divertida y colorida",
    "Documental profesional": "estilo documental realista, cámara en mano, natural",
    "Blanco y negro clásico": "blanco y negro, estilo cine clásico de los 50",
    "Fantasía épica": "fantasía épica, iluminación dramática, efectos mágicos"
}

estilo_prompt = estilos_grok[estilo]

# Área para el guion
guion = st.text_area(
    "Pega tu guion aquí (en español)",
    height=300,
    placeholder="""
ESCENA 1: Interior - Cocina - Día
ANA (mujer de 30 años, pelo largo negro, vestido rojo): ¡Buenos días, mamá!

ESCENA 2: Interior - Cocina - Día
MAMÁ (mujer de 60 años, pelo corto gris, delantal azul): Hola hija, ¿dormiste bien?
ANA: Sí, gracias. ¿Qué hay de desayuno?
"""
)

if st.button("🚀 Procesar Guion y Generar Prompts") and guion.strip():
    with st.spinner("Analizando guion y creando prompts optimizados..."):
        # Parsear escenas
        escenas_raw = re.split(r'ESCENA\s*\d+[:\-–]', guion, flags=re.IGNORECASE)
        escenas = [e.strip() for e in escenas_raw if e.strip()]

        personajes = {}  # Para guardar referencias de personajes

        st.success("¡Prompts listos! Copialos y usalos en Grok Imagine.")

        for i, escena in enumerate(escenas):
            st.subheader(f"Escena {i+1}")

            lineas = [l.strip() for l in escena.split('\n') if l.strip()]
            descripcion = lineas[0] if lineas else ""
            dialogos = [l for l in lineas[1:] if ':' in l]

            # Detectar y crear referencias de personajes
            referencias_prompt = ""
            for dialogo in dialogos:
                if ':' in dialogo:
                    parte_personaje = dialogo.split(':')[0]
                    nombre = re.split(r'\(|,', parte_personaje)[0].strip()
                    descripcion_personaje = ""
                    if '(' in parte_personaje and ')' in parte_personaje:
                        descripcion_personaje = parte_personaje.split('(')[1].split(')')[0]

                    if nombre not in personajes:
                        ref_prompt = f"Retrato frontal detallado de {nombre}: {descripcion_personaje}, expresión neutra, fondo blanco limpio, alta resolución, {estilo_prompt}"
                        st.info(f"**Imagen referencia para {nombre}:**\n\n`{ref_prompt}`\n\nGenerá esta imagen primero en Grok (modo imagen) y guardala.")
                        personajes[nombre] = True
                        referencias_prompt += f"{nombre} tiene exactamente la misma apariencia que en la imagen de referencia. "

            # Prompt final para video
            texto_dialogos = ". ".join([d.split(':', 1)[1].strip() for d in dialogos if ':' in d])
            prompt_video = f"{descripcion}. {referencias_prompt}Diálogos en español neutro: \"{texto_dialogos}\". Movimiento suave de cámara, duración 10-15 segundos, audio sincronizado con voces naturales en español neutro, alta calidad. {estilo_prompt}."

            st.code(prompt_video, language="text")

            st.markdown("""
**Instrucciones rápidas:**
1. Abrí grok.com o la app Grok.
2. Pegá el prompt de arriba.
3. Si tenés la imagen referencia del personaje, súbela (image-to-video) para máxima consistencia.
4. Generá el video y descargalo.
5. Repetí por cada escena.
""")

        st.balloons()
        st.info("💡 **Tip final:** Una vez tengas todos los clips, unilos gratis con CapCut, iMovie o DaVinci Resolve.")

else:
    if guion.strip():
        st.warning("Presioná el botón para procesar el guion.")
    else:
        st.info("Pega tu guion arriba y elegí un estilo para comenzar.")

st.caption("Hecho con ❤️ usando Grok y Streamlit")