import streamlit as st

# ================= FUNCIONES =================

def sumar_13_decimales_redondeados(valor):
    texto = f"{valor:.20f}"
    dec = texto.split(".")[1]

    primeros_13 = list(map(int, dec[:13]))
    dec_14 = int(dec[13])

    if dec_14 >= 5:
        primeros_13[-1] += 1

    return sum(primeros_13)

def normalizar_2_digitos(n):
    return int(str(n)[-2:].zfill(2))

def inverso(n):
    return int(str(n).zfill(2)[::-1])

def procesar(nb, divisor):
    r = sumar_13_decimales_redondeados(nb / divisor)
    return normalizar_2_digitos(r)

# ================= INTERFAZ =================

st.set_page_config(
    page_title="Pales Numerológicos",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 Pales Numerológicos")
st.markdown("Ingrese dos números de **dos dígitos** y seleccione el divisor.")

col1, col2 = st.columns(2)

with col1:
    nb1_txt = st.text_input("NB1", max_chars=2, placeholder="Ej: 09")

with col2:
    nb2_txt = st.text_input("NB2", max_chars=2, placeholder="Ej: 70")

divisor = st.selectbox("Divisor", [1110, 1220, 1330], index=1)

st.divider()

if st.button("🔢 Calcular", use_container_width=True):
    try:
        # Validación
        if not (len(nb1_txt) == 2 and len(nb2_txt) == 2 and
                nb1_txt.isdigit() and nb2_txt.isdigit()):
            st.error("❌ Ingrese números de dos dígitos (ej: 09, 70)")
            st.stop()

        nb1 = int(nb1_txt)
        nb2 = int(nb2_txt)

        # Procesar
        r1 = procesar(nb1, divisor)
        r2 = procesar(nb2, divisor)

        i1 = inverso(r1)
        i2 = inverso(r2)

        st.success("✅ Cálculo completado")

        c1, c2 = st.columns(2)
        with c1:
            st.metric("NB1", f"{r1:02d}", f"Inverso {i1:02d}")
        with c2:
            st.metric("NB2", f"{r2:02d}", f"Inverso {i2:02d}")

        # Pales cruzados
        pales = {
            (r1, r2),
            (r1, i2),
            (i1, r2),
            (i1, i2),
        }

        excluidos = {(56,65), (65,56), (23,32), (32,23)}
        pales = [p for p in pales if p not in excluidos and p[0] != p[1]]

        st.subheader("🎲 Pales posibles")

        if pales:
            for a, b in sorted(pales):
                st.write(f"👉 **{a:02d} - {b:02d}**")
        else:
            st.warning("No hay pales válidos.")

    except Exception as e:
        st.error(f"ERROR: {e}")
