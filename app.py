import streamlit as st
from google import genai
from google.genai.errors import ClientError

# =====================================================
# CONFIGURACIÓN GENERAL DE LA APP
# =====================================================

st.set_page_config(
    page_title="Prompt Engineering Lab",
    page_icon="🤖",
    layout="wide"
)

# =====================================================
# CONEXIÓN CON GEMINI
# =====================================================

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# =====================================================
# FUNCIÓN GENERAL PARA CONSULTAR EL LLM
# =====================================================

def consultar_llm(prompt):
    try:
        respuesta = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return respuesta.text

    except ClientError as e:
        if "RESOURCE_EXHAUSTED" in str(e):
            return """
⚠️ Se alcanzó el límite gratuito de consultas de Gemini.

Posibles soluciones:

1. Esperar el reinicio de la cuota.
2. Crear un nuevo proyecto en Google AI Studio.
3. Usar otra API Key disponible.
4. Activar facturación si se requiere mayor uso.
"""
        else:
            return f"Ocurrió un error: {e}"


# =====================================================
# TÉCNICAS DE PROMPT ENGINEERING
# =====================================================

def zero_shot(tema):
    prompt = f"""
Explica el siguiente tema:

{tema}
"""
    return consultar_llm(prompt)


def one_shot(tema):
    prompt = f"""
Ejemplo:

Tema:
Árbol de Decisión

Explicación:
Un árbol de decisión es un modelo de machine learning que permite tomar decisiones mediante reglas.
Se representa como una estructura similar a un árbol, donde cada nodo evalúa una condición y cada rama representa una posible decisión.
Es útil para problemas de clasificación y regresión.

Ahora explica el siguiente tema:

Tema:
{tema}
"""
    return consultar_llm(prompt)


def few_shot(tema):
    prompt = f"""
Ejemplo 1:

Tema:
Árbol de Decisión

Explicación:
Un árbol de decisión es un modelo que toma decisiones mediante reglas.
Divide los datos en ramas según condiciones y permite resolver problemas de clasificación o regresión.

Ejemplo 2:

Tema:
K-Means

Explicación:
K-Means es un algoritmo de clustering que agrupa observaciones similares.
Su objetivo es formar grupos donde los elementos dentro de cada grupo sean parecidos entre sí.

Ejemplo 3:

Tema:
Random Forest

Explicación:
Random Forest es un modelo de ensamble compuesto por varios árboles de decisión.
Combina múltiples árboles para mejorar la precisión y reducir el sobreajuste.

Ahora explica el siguiente tema:

Tema:
{tema}
"""
    return consultar_llm(prompt)


def role_prompting(tema):
    prompt = f"""
Actúa como profesor universitario de Estadística Aplicada.

Explica el siguiente tema para estudiantes que recién están aprendiendo modelos de clasificación:

Tema:
{tema}

Incluye:
1. Definición
2. ¿Para qué sirve?
3. Ejemplo aplicado
4. Interpretación básica
"""
    return consultar_llm(prompt)


def chain_of_thought(tema):
    prompt = f"""
Explica el siguiente tema paso a paso:

Tema:
{tema}

Organiza tu respuesta siguiendo este orden:

1. ¿Qué problema intenta resolver?
2. ¿Cuál es la variable dependiente?
3. ¿Qué tipo de salida genera?
4. ¿Cómo se interpreta el resultado?
5. Ejemplo aplicado en una empresa
6. Conclusión
"""
    return consultar_llm(prompt)


def structured_output(tema):
    prompt = f"""
Explica el siguiente tema:

Tema:
{tema}

Responde únicamente en formato JSON con esta estructura:

{{
  "tema": "",
  "definicion": "",
  "objetivo": "",
  "variable_dependiente": "",
  "tipo_de_problema": "",
  "ejemplo_aplicado": "",
  "interpretacion": "",
  "ventajas": [],
  "limitaciones": []
}}
"""
    return consultar_llm(prompt)


# =====================================================
# INTERFAZ DE USUARIO
# =====================================================

st.title("🤖 Prompt Engineering Lab")

st.markdown("""
Aplicación educativa para comparar diferentes técnicas de **Prompt Engineering**
utilizando un mismo tema y el modelo Gemini.

La idea principal es demostrar que:

**Mismo modelo + distinto prompt = distinta respuesta**
""")

st.sidebar.title("Menú")
st.sidebar.info("Nivel 2: Prompt Engineering")

st.sidebar.markdown("""
### Técnicas incluidas

- Zero-Shot
- One-Shot
- Few-Shot
- Role Prompting
- Chain of Thought
- Structured Output
""")

tema = st.text_input(
    "Escribe el tema a analizar:",
    value="Regresión Logística"
)

st.markdown("---")

# =====================================================
# BOTÓN PRINCIPAL
# =====================================================

if st.button("🚀 Generar comparación de prompts"):

    if tema.strip():

        with st.spinner("Consultando Gemini y generando respuestas..."):

            respuesta_zero = zero_shot(tema)
            respuesta_one = one_shot(tema)
            respuesta_few = few_shot(tema)
            respuesta_role = role_prompting(tema)
            respuesta_cot = chain_of_thought(tema)
            respuesta_structured = structured_output(tema)

        st.success("Comparación generada correctamente.")

        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "Zero-Shot",
            "One-Shot",
            "Few-Shot",
            "Role Prompting",
            "Chain of Thought",
            "Structured Output"
        ])

        with tab1:
            st.subheader("1. Zero-Shot Prompting")
            st.markdown("""
            El modelo recibe una instrucción directa sin ejemplos previos.
            """)
            st.write(respuesta_zero)

        with tab2:
            st.subheader("2. One-Shot Prompting")
            st.markdown("""
            El modelo recibe un ejemplo antes de resolver la nueva tarea.
            """)
            st.write(respuesta_one)

        with tab3:
            st.subheader("3. Few-Shot Prompting")
            st.markdown("""
            El modelo recibe varios ejemplos para imitar el patrón de respuesta.
            """)
            st.write(respuesta_few)

        with tab4:
            st.subheader("4. Role Prompting")
            st.markdown("""
            El modelo asume un rol específico para adaptar el tono, enfoque y profundidad.
            """)
            st.write(respuesta_role)

        with tab5:
            st.subheader("5. Chain of Thought")
            st.markdown("""
            El modelo organiza la respuesta paso a paso para mejorar la explicación.
            """)
            st.write(respuesta_cot)

        with tab6:
            st.subheader("6. Structured Output")
            st.markdown("""
            El modelo responde usando una estructura definida, útil para automatización.
            """)
            st.code(respuesta_structured, language="json")

        # =====================================================
        # TABLA COMPARATIVA
        # =====================================================

        st.markdown("---")
        st.subheader("📊 Comparación general de técnicas")

        st.dataframe({
            "Técnica": [
                "Zero-Shot",
                "One-Shot",
                "Few-Shot",
                "Role Prompting",
                "Chain of Thought",
                "Structured Output"
            ],
            "Calidad esperada": [
                "Media",
                "Media-Alta",
                "Alta",
                "Alta",
                "Alta",
                "Alta"
            ],
            "Nivel de detalle": [
                "Bajo/Medio",
                "Medio",
                "Medio/Alto",
                "Alto",
                "Muy alto",
                "Alto"
            ],
            "Formato": [
                "Libre",
                "Imita un ejemplo",
                "Imita varios ejemplos",
                "Académico",
                "Paso a paso",
                "JSON / Estructurado"
            ],
            "Uso recomendado": [
                "Consultas rápidas",
                "Guiar estilo básico",
                "Mayor consistencia",
                "Adaptar a una audiencia",
                "Problemas complejos",
                "Integración con sistemas"
            ]
        })

    else:
        st.warning("Por favor, escribe un tema antes de generar la comparación.")


# =====================================================
# PIE DE PÁGINA
# =====================================================

st.markdown("---")

st.markdown("""
###  Conclusión

El Prompt Engineering permite mejorar la calidad de las respuestas de un LLM mediante instrucciones más claras, ejemplos, roles, razonamiento paso a paso y formatos estructurados.

Este laboratorio demuestra que la calidad de la respuesta no depende únicamente del modelo, sino también de cómo se formula el prompt.
""")