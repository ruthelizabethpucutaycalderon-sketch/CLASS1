import streamlit as st
import random
import time

# Función para generar una ecuación de primer grado
def generar_ecuacion():
    a = random.randint(1, 10)
    b = random.randint(-10, 10)
    solucion = -b // a if b % a == 0 else None
    return a, b, solucion

# Inicializa el estado si no existe
if "a" not in st.session_state:
    st.session_state.a, st.session_state.b, st.session_state.solucion = generar_ecuacion()
    st.session_state.mostrar_globos = False
    st.session_state.intentos = 0

st.title("🎓 Resuelve la ecuación de primer grado")

a = st.session_state.a
b = st.session_state.b
solucion = st.session_state.solucion

# Muestra la ecuación
st.latex(f"{a}x + ({b}) = 0")

# Input para ingresar la respuesta
respuesta = st.text_input("Ingresa el valor de x (solo enteros):")

# Botón para verificar la respuesta
if st.button("Verificar"):
    try:
        x = int(respuesta)
        if x == solucion:
            st.success("✅ ¡Correcto!")
            st.session_state.mostrar_globos = True
        else:
            st.session_state.intentos += 1
            st.error("❌ Respuesta incorrecta. Intenta nuevamente.")
            st.session_state.mostrar_globos = False
    except ValueError:
        st.warning("⚠️ Por favor ingresa un número entero válido.")

# Mostrar animación si es correcto
if st.session_state.mostrar_globos:
    st.balloons()
    st.write("🎉 ¡Bien hecho!")

# Botón para generar una nueva ecuación
if st.button("Nueva ecuación"):
    st.session_state.a, st.session_state.b, st.session_state.solucion = generar_ecuacion()
    st.session_state.mostrar_globos = False
    st.session_state.intentos = 0
    st.experimental_rerun()
