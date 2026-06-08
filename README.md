# 🤖 Prompt Engineering Lab

Aplicación desarrollada en Python utilizando **Streamlit** y **Google Gemini** para demostrar el impacto de diferentes técnicas de Prompt Engineering sobre las respuestas generadas por un Large Language Model (LLM).

---

# 📚 Descripción

El objetivo de este proyecto es comparar distintas técnicas de Prompt Engineering utilizando un mismo tema de entrada.

La aplicación permite observar cómo un mismo modelo puede generar respuestas diferentes dependiendo de la forma en que se formula el prompt.

---

# 🎯 Objetivos

* Comprender el concepto de Prompt Engineering.
* Analizar el efecto de distintas técnicas de prompting.
* Comparar calidad, precisión y formato de las respuestas.
* Desarrollar una aplicación web basada en Gemini.
* Desplegar una aplicación en Streamlit Cloud.

---

# 🚀 Tecnologías utilizadas

* Python
* Streamlit
* Google Gemini API
* Google GenAI SDK

---

# 🧠 Técnicas implementadas

## 1. Zero-Shot Prompting

El modelo recibe únicamente una instrucción.

Ejemplo:

```text
Explica Regresión Logística.
```

Características:

* No utiliza ejemplos.
* Respuestas rápidas.
* Fácil implementación.

---

## 2. One-Shot Prompting

Se proporciona un ejemplo antes de realizar la tarea.

Ejemplo:

```text
Tema: Árbol de Decisión
Explicación: ...

Ahora explica:
Regresión Logística
```

Características:

* Mejora la estructura.
* Reduce ambigüedad.
* Facilita el aprendizaje del patrón.

---

## 3. Few-Shot Prompting

Se proporcionan varios ejemplos.

Características:

* Mayor consistencia.
* Respuestas más estables.
* Mejor calidad general.

---

## 4. Role Prompting

Se asigna un rol al modelo.

Ejemplo:

```text
Actúa como profesor universitario de Estadística Aplicada.
```

Características:

* Adapta el tono.
* Ajusta el nivel técnico.
* Personaliza la explicación.

---

## 5. Chain of Thought (CoT)

El modelo razona paso a paso.

Ejemplo:

```text
Piensa paso a paso antes de responder.
```

Características:

* Mejor razonamiento.
* Útil para problemas complejos.
* Explicaciones más detalladas.

---

## 6. Structured Output

La salida sigue una estructura específica.

Ejemplo:

```json
{
  "tema": "",
  "definicion": "",
  "ejemplo": ""
}
```

Características:

* Salidas consistentes.
* Fácil integración con sistemas.
* Ideal para automatización.

---

# 📂 Estructura del proyecto

```text
Prompt-Engineering-Lab/
│
├── app.py
├── requirements.txt
├── README.md
```

---

# ⚙️ Funcionalidades

La aplicación permite:

* Comparar 6 técnicas de Prompt Engineering.
* Analizar un mismo tema con distintos prompts.
* Visualizar diferencias en:

  * Calidad
  * Precisión
  * Nivel de detalle
  * Formato de salida
* Comparar resultados mediante pestañas interactivas.

---

# 📦 Instalación local

## 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/Prompt-Engineering-Lab.git
```

```bash
cd Prompt-Engineering-Lab
```

---

## 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 3. Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación estará disponible en:

```text
http://localhost:8501
```

---

# 🔑 Configuración de Gemini API

La aplicación utiliza Google Gemini para generar las respuestas.

---

## Obtener una API Key

1. Ingresar a:

https://aistudio.google.com

2. Seleccionar:

```text
Get API Key
```

3. Crear una nueva API Key.

4. Copiar la clave generada.

---

# ☁️ Despliegue en Streamlit Cloud

## 1. Crear la aplicación

Seleccionar:

```text
Repository: Prompt-Engineering-Lab
Branch: main
Main file path: app.py
```

---

## 2. Configurar Secrets

Antes de desplegar:

```text
Advanced settings
↓
Secrets
```

Agregar:

```toml
GEMINI_API_KEY = "TU_API_KEY_DE_GEMINI"
```

Ejemplo:

```toml
GEMINI_API_KEY = "AIzaSyXXXXXXXXXXXXXXXXXXXX"
```

---

## 3. Desplegar

Presionar:

```text
Deploy
```

---

# 🔒 Seguridad

Nunca almacenar la API Key directamente en:

* app.py
* GitHub
* README

La aplicación obtiene la clave mediante:

```python
st.secrets["GEMINI_API_KEY"]
```

lo que permite proteger las credenciales.

---

# 📄 requirements.txt

```txt
streamlit
google-genai
```

---

# 📊 Resultados esperados

Al utilizar un mismo tema, por ejemplo:

```text
Regresión Logística
```

la aplicación mostrará seis respuestas distintas:

* Zero-Shot
* One-Shot
* Few-Shot
* Role Prompting
* Chain of Thought
* Structured Output

permitiendo comparar el efecto de cada técnica.

---

# 🎓 Aprendizajes obtenidos

Este proyecto permite comprender:

* Qué es Prompt Engineering.
* Cómo diseñar prompts efectivos.
* Cómo mejorar respuestas de un LLM.
* Cómo controlar formatos de salida.
* Cómo desarrollar aplicaciones con Streamlit.
* Cómo desplegar soluciones basadas en IA.

---

# 🚀 Roadmap del Curso

```text
✅ Nivel 1 → LLM Foundations

✅ Nivel 2 → Prompt Engineering

⬜ Nivel 3 → Embeddings

⬜ Nivel 4 → RAG

⬜ Nivel 5 → AI Agents

⬜ Nivel 6 → Agent Frameworks

⬜ Nivel 7 → Multi-Agent Systems
```

---

# 👨‍🏫 Autor

**Mg. Sc. Aldo Richard Meza Rodríguez**

Universidad Nacional Agraria La Molina

Curso: Ciencia de Datos II

Tema: Prompt Engineering con Large Language Models (LLM)
