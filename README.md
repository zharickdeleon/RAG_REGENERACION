# 🧬 Asistente RAG para Investigación en Medicina Regenerativa

## Descripción

Este proyecto implementa un sistema **RAG (Retrieval-Augmented Generation)** para consultar literatura científica sobre medicina regenerativa utilizando artículos obtenidos desde PubMed.

El sistema recupera los artículos científicos más relevantes mediante búsqueda semántica y utiliza un modelo de lenguaje local (Ollama + Llama) para generar respuestas fundamentadas únicamente en la evidencia recuperada.

---

## Objetivo

Construir un asistente capaz de responder preguntas sobre medicina regenerativa apoyándose en artículos científicos reales, evitando respuestas inventadas y proporcionando el contexto utilizado para generar la respuesta.

---

## Arquitectura

```
Usuario
   │
   ▼
Streamlit (Interfaz)
   │
   ▼
Pregunta
   │
   ▼
Sentence Transformers
(Embeddings)
   │
   ▼
ChromaDB
(Búsqueda vectorial)
   │
   ▼
Artículos científicos
(PubMed)
   │
   ▼
Ollama + Llama 3.2
   │
   ▼
Respuesta fundamentada
```

---

## Tecnologías utilizadas

- Python
- Streamlit
- ChromaDB
- Sentence Transformers
- Hugging Face
- BioPython
- PubMed (NCBI Entrez)
- Ollama
- Llama 3.2

---

## Estructura del proyecto

```
RAG_Regeneracion/

│
├── app.py
├── rag.py
├── llm.py
├── ingest.py
├── embeddings.py
├── test_rag.py
│
├── data/
│   └── pubmed/
│       └── articulos.json
│
├── chroma_db/
│
├── requirements.txt
│
└── README.md
```

---

## Flujo de funcionamiento

### 1. Descarga de artículos

`ingest.py`

- Consulta PubMed mediante la API Entrez.
- Descarga artículos científicos.
- Guarda la información en formato JSON.

Información almacenada:

- PMID
- Título
- Abstract
- Autores
- Revista

---

### 2. Construcción de la base vectorial

`embeddings.py`

Cada artículo se transforma en un embedding utilizando:

```
all-MiniLM-L6-v2
```

Los vectores se almacenan en ChromaDB junto con sus metadatos.

---

### 3. Recuperación semántica

`rag.py`

Cuando el usuario realiza una pregunta:

1. Se genera un embedding de la consulta.
2. Se buscan los documentos más similares.
3. Se recuperan los artículos relevantes.
4. Se construye el contexto para el modelo de lenguaje.

---

### 4. Generación de respuesta

`llm.py`

El contexto recuperado se envía a un modelo local ejecutado mediante Ollama.

Modelo utilizado:

```
llama3.2:3b
```

El modelo genera una respuesta basada únicamente en los artículos recuperados.

---

### 5. Interfaz

`app.py`

La aplicación utiliza Streamlit para:

- ingresar preguntas
- recuperar artículos
- mostrar la respuesta generada
- visualizar los artículos utilizados como evidencia


### Pantalla principal

![Pantalla principal](assets/interfaz.png)

### Ejemplo de consulta

![Consulta](assets/consulta.pdf)

---

## Instalación

Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/RAG_Regeneracion.git
```

Entrar al proyecto

```bash
cd RAG_Regeneracion
```

Crear un entorno virtual

```bash
python -m venv .venv
```

Activarlo

Windows

```bash
.\.venv\Scripts\activate
```

Instalar dependencias

```bash
pip install -r requirements.txt
```

Instalar Ollama

https://ollama.com/download

Descargar el modelo

```bash
ollama pull llama3.2:3b
```

---

## Uso

### Descargar artículos científicos

```bash
python ingest.py
```

### Crear la base vectorial

```bash
python embeddings.py
```

### Ejecutar la aplicación

```bash
streamlit run app.py
```

---

## Ejemplo de consulta

Pregunta:

> ¿Qué biomateriales se utilizan para regenerar cartílago?

El sistema:

- recupera los artículos más relevantes
- construye el contexto científico
- genera una respuesta utilizando el modelo local
- muestra los artículos empleados como evidencia

---

## Habilidades técnicas demostradas

- Consumo de APIs científicas (PubMed)
- Procesamiento de información biomédica
- Ingeniería de prompts
- Embeddings semánticos
- Búsqueda vectorial
- Bases de datos vectoriales (ChromaDB)
- Arquitecturas RAG
- Integración de modelos LLM locales mediante Ollama
- Desarrollo de interfaces con Streamlit
- Desarrollo de aplicaciones de IA con Python

---

## Retos encontrados

Durante el desarrollo surgieron varios desafíos técnicos que requirieron
investigación y depuración.

### Compatibilidad de Python

Inicialmente se utilizó Python 3.13, pero varias librerías del ecosistema
de IA aún no ofrecían compatibilidad completa.

**Solución**

Migrar el proyecto a Python 3.11.

---

### Integración con modelos LLM

El proyecto comenzó utilizando la API de OpenAI.

Posteriormente se migró a Ollama para ejecutar modelos locales,
eliminando la dependencia de claves API y costos por uso.

---

### Gestión de memoria

El modelo Llama 3.1 8B no podía ejecutarse correctamente en un equipo
con 8 GB de RAM.

**Solución**

Se reemplazó por Llama 3.2 3B, que ofrece un mejor equilibrio entre
consumo de memoria y calidad de respuesta.

---

### Construcción de la base vectorial

Fue necesario reconstruir completamente la base ChromaDB para incluir
metadatos como autores, revista y PMID.

---

### Integración de componentes

Se integró un flujo completo compuesto por:

- PubMed
- Sentence Transformers
- ChromaDB
- Ollama
- Streamlit

permitiendo realizar consultas semánticas sobre literatura científica.

---

## Autor

Desarrollado como proyecto personal para el aprendizaje de:

- Inteligencia Artificial
- Retrieval-Augmented Generation (RAG)
- Procesamiento de Lenguaje Natural (NLP)
- Sistemas de búsqueda semántica
- Modelos de lenguaje de gran escala (LLMs)