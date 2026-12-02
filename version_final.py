import datetime
import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="EsSalud - Programación de Citas", page_icon="🏥", layout="centered"
)

# Estilos visuales (APF3 Accesibilidad + APF4 Adaptación Móvil)
st.markdown(
    """
    <style>
    .main-header { font-size: 28px; font-weight: bold; color: #0056b3; }
    .step-text { font-size: 18px; font-weight: bold; color: #333; margin-top: 20px; }
    .success-msg { padding: 15px; background-color: #d4edda; color: #155724; border-radius: 5px; border-left: 5px solid #28a745; }
    
    /* Ley de Fitts: Botones en bloque ancho completo */
    div.stButton > button {
        width: 100%;
        min-height: 50px;
        font-size: 16px !important;
        font-weight: bold !important;
    }

    /* WCAG 2.1 AA: Aviso crítico 16px alto contraste */
    .aviso-critico {
        background-color: #FFD600;
        color: #000000;
        padding: 16px;
        border-radius: 8px;
        border: 2px solid #B28900;
        font-size: 16px;
        font-weight: bold;
        margin: 12px 0;
    }

    /* Adaptación móvil: Identificador visible sin abrir sidebar */
    .banner-paciente {
        background-color: #E3F2FD;
        color: #0D47A1;
        padding: 12px;
        border-radius: 6px;
        border-left: 5px solid #0056b3;
        font-size: 16px;
        font-weight: bold;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    '<p class="main-header">🏥 Portal de Citas - EsSalud</p>',
    unsafe_allow_html=True,
)

# Estado de sesión para conectar el Asistente por Voz con el Formulario
if "idx_perfil" not in st.session_state:
  st.session_state.idx_perfil = 0
if "idx_familiar" not in st.session_state:
  st.session_state.idx_familiar = 0
if "idx_centro" not in st.session_state:
  st.session_state.idx_centro = 0
if "idx_especialidad" not in st.session_state:
  st.session_state.idx_especialidad = 0
if "horario_sel" not in st.session_state:
  st.session_state.horario_sel = "08:00 AM - 08:30 AM"

# Barra lateral (Escritorio)
st.sidebar.markdown("### 👤 Mi Perfil")
st.sidebar.info("Seleccione para quién es la cita:")
perfil_seleccionado = st.sidebar.radio(
    "Seleccione perfil:",
    ["Mi cuenta (Titular)", "Familiar dependiente (Hijo/Esposo)"],
    index=st.session_state.idx_perfil,
    label_visibility="collapsed",
)

if perfil_seleccionado == "Familiar dependiente (Hijo/Esposo)":
  familiar = st.sidebar.selectbox(
      "Seleccione el familiar registrado:",
      ["María Mendez (Madre)", "Juan Benito (Padre)"],
      index=st.session_state.idx_familiar,
  )
else:
  familiar = "Jose Benito (Titular)"

st.sidebar.divider()
st.sidebar.button("🚪 Cerrar Sesión")

# Menú principal de navegación (con pestaña de Interacción Emergente 8.2)
pestana1, pestana_voz, pestana2 = st.tabs(
    ["📅 Nueva Cita", "🎙️ Asistente por Voz (IA)", "📋 Mis Citas Programadas"]
)

# ==========================================
# PESTAÑA: ASISTENTE POR VOZ / IA (APARTADO 8.2)
# ==========================================
with pestana_voz:
  st.markdown(
      '<p class="step-text">🎙️ Agendamiento Asistido por Voz e IA</p>',
      unsafe_allow_html=True,
  )
  st.write(
      "Dicta o escribe tu solicitud en lenguaje natural para completar los pasos"
      " automáticamente."
  )

  audio = st.audio_input("Presione el micrófono para dictar su cita")
  if audio:
    st.info(
        "Audio capturado correctamente. Listo para procesamiento de lenguaje"
        " natural."
    )

  comando_voz = st.text_input(
      "Transcripción / Prueba de comando natural:",
      placeholder=(
          "Ej: Cita de Medicina General en el Rebagliati para mi mamá por la"
          " mañana"
      ),
  )

  if st.button("✨ Procesar solicitud con IA", type="primary"):
    txt = comando_voz.lower()
    detectados = []

    if any(p in txt for p in ["mamá", "mama", "madre", "familiar"]):
      st.session_state.idx_perfil = 1
      st.session_state.idx_familiar = 0
      detectados.append("Paciente: María Mendez (Madre)")
    elif any(p in txt for p in ["papá", "papa", "padre"]):
      st.session_state.idx_perfil = 1
      st.session_state.idx_familiar = 1
      detectados.append("Paciente: Juan Benito (Padre)")
    elif "para mí" in txt or "titular" in txt:
      st.session_state.idx_perfil = 0
      detectados.append("Paciente: Jose Benito (Titular)")

    if "rebagliati" in txt:
      st.session_state.idx_centro = 1
      detectados.append("Centro: Hospital Edgardo Rebagliati")
    elif "almenara" in txt:
      st.session_state.idx_centro = 2
      detectados.append("Centro: Hospital Guillermo Almenara")
    elif "chincha" in txt:
      st.session_state.idx_centro = 3
      detectados.append("Centro: Policlínico Chincha")

    if "medicina general" in txt:
      st.session_state.idx_especialidad = 1
      detectados.append("Especialidad: Medicina General")
    elif "cardiología" in txt or "cardiologia" in txt:
      st.session_state.idx_especialidad = 2
      detectados.append("Especialidad: Cardiología")
    elif "geriatría" in txt or "geriatria" in txt:
      st.session_state.idx_especialidad = 3
      detectados.append("Especialidad: Geriatría")
    elif "odontología" in txt or "odontologia" in txt:
      st.session_state.idx_especialidad = 4
      detectados.append("Especialidad: Odontología")

    if "mañana" in txt or "8" in txt:
      st.session_state.horario_sel = "08:00 AM - 08:30 AM"
      detectados.append("Horario: 08:00 AM - 08:30 AM")
    elif "9" in txt or "media mañana" in txt:
      st.session_state.horario_sel = "09:30 AM - 10:00 AM"
      detectados.append("Horario: 09:30 AM - 10:00 AM")

    if detectados:
      st.success(
          "✅ **¡Datos cargados en la pestaña 'Nueva Cita'!**\n\n- "
          + "\n- ".join(detectados)
      )
      st.info(
          "Cambie a la pestaña **📅 Nueva Cita** para verificar y confirmar."
      )
    else:
      st.warning(
          "No se detectaron datos claros. Intente con: *'Medicina General en el"
          " Rebagliati para mi mamá por la mañana'*."
      )

# ==========================================
# PESTAÑA 1: NUEVA CITA (ADAPTACIÓN MÓVIL 8.1)
# ==========================================
with pestana1:
  col1, col2 = st.columns([3, 1])
  with col1:
    nombre_mostrar = (
        familiar
        if perfil_seleccionado != "Mi cuenta (Titular)"
        else "Titular (Jose Benito)"
    )
    st.markdown(
        f'<div class="banner-paciente">Agendando cita para:'
        f" {nombre_mostrar}</div>",
        unsafe_allow_html=True,
    )
  with col2:
    if st.button("🔄 Reiniciar selección"):
      st.session_state.idx_centro = 0
      st.session_state.idx_especialidad = 0
      st.rerun()

  # Control de perfil accesible en móvil (cuando el sidebar se colapsa)
  with st.expander(
      "📱 Cambiar paciente aquí",
      expanded=False,
  ):
    p_movil = st.radio(
        "¿Para quién es la cita?",
        ["Mi cuenta (Titular)", "Familiar dependiente (Hijo/Esposo)"],
        index=st.session_state.idx_perfil,
        key="radio_movil",
    )
    if p_movil == "Familiar dependiente (Hijo/Esposo)":
      familiar = st.selectbox(
          "Familiar:",
          ["María Mendez (Madre)", "Juan Benito (Padre)"],
          index=st.session_state.idx_familiar,
          key="fam_movil",
      )
      perfil_seleccionado = p_movil

  st.progress(25)

  # Paso 1: Centro de Atención y Especialidad
  st.markdown(
      '<p class="step-text">Paso 1: Centro de Atención y Especialidad</p>',
      unsafe_allow_html=True,
  )
  centros = [
      "Seleccione",
      "Hospital Edgardo Rebagliati",
      "Hospital Guillermo Almenara",
      "Policlínico Chincha",
  ]
  centro = st.selectbox(
      "Seleccione su Centro de Atención (Red):",
      centros,
      index=st.session_state.idx_centro,
  )

  especialidades = [
      "Seleccione",
      "Medicina General",
      "Cardiología",
      "Geriatría",
      "Odontología",
  ]
  especialidad = st.selectbox(
      "Seleccione la Especialidad:",
      especialidades,
      index=st.session_state.idx_especialidad,
  )

  if centro != "Seleccione" and especialidad != "Seleccione":
    st.progress(60)

    # Paso 2: Selección de Médico y Horario
    st.markdown(
        '<p class="step-text">Paso 2: Fechas y Horarios Disponibles</p>',
        unsafe_allow_html=True,
    )

    hoy = datetime.date.today()
    fecha = st.date_input(
        "Seleccione la fecha preferida:",
        value=hoy + datetime.timedelta(days=1),
        min_value=hoy,
    )

    if fecha.weekday() == 6:
      st.error(
          "⚠️ No hay atención los días domingo. Por favor seleccione otra"
          " fecha."
      )
    else:
      medico = st.selectbox(
          "Seleccione el médico:",
          ["Dr. Carlos Mendoza", "Dra. Ana Rojas (Disponible hoy)"],
      )

      st.write("**Seleccione el horario (botones ampliados):**")
      horarios = [
          "08:00 AM - 08:30 AM",
          "09:30 AM - 10:00 AM",
          "11:00 AM - 11:30 AM (Último cupo)",
      ]

      # Botones en bloque ampliados (Ley de Fitts)
      for h in horarios:
        es_sel = st.session_state.horario_sel == h
        if st.button(
            f"{'✅' if es_sel else '🕒'} {h}",
            key=f"h_{h}",
            type="primary" if es_sel else "secondary",
        ):
          st.session_state.horario_sel = h
          st.rerun()

      horario = st.session_state.horario_sel

      if horario:
        st.progress(90)
        st.markdown(
            '<p class="step-text">Paso 3: Confirmación</p>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="aviso-critico">⚠️ Recuerde que tiene 2 minutos para'
            " confirmar este horario antes de que sea liberado.</div>",
            unsafe_allow_html=True,
        )

        if st.button("✅ Confirmar Cita Médica", type="primary"):
          st.progress(100)
          st.markdown(
              f"""
                    <div class="success-msg">
                        <b>¡Cita Confirmada Exitosamente!</b><br>
                        <b>Paciente:</b> {familiar}<br>
                        <b>Especialidad:</b> {especialidad} en {centro}<br>
                        <b>Médico:</b> {medico}<br>
                        <b>Fecha y Hora:</b> {fecha} a las {horario[:8]}<br>
                        <b>Código de Reserva:</b> ESS-2026-X98V
                    </div>
                    """,
              unsafe_allow_html=True,
          )

# ==========================================
# PESTAÑA 2: MIS CITAS PROGRAMADAS (TAREA 3)
# ==========================================
with pestana2:
  st.markdown('<p class="step-text">Citas Próximas</p>', unsafe_allow_html=True)

  col1, col2 = st.columns([3, 1])
  with col1:
    st.info("**Medicina General**\n\nHospital Rebagliati - 15/10/2026 09:00 AM")
  with col2:
    if st.button("❌ Cancelar Cita"):
      st.error(
          "¿Está seguro que desea cancelar esta cita? Esta acción no se puede"
          " deshacer."
      )
      st.button("Sí, cancelar definitivamente")