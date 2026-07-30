import streamlit as st

from rag import (
    buscar_documentos,
    obtener_contexto
)

from llm import generar_respuesta


st.set_page_config(
    page_title="Asistente RAG",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 Asistente de Investigación Regenerativa")

st.write(
    "Consulta literatura científica sobre medicina regenerativa."
)

pregunta = st.text_input(
    "Escribe tu pregunta"
)

if st.button("Buscar"):

    if pregunta == "":
        st.warning(
            "Escribe una pregunta."
        )

    else:

        with st.spinner(
            "Buscando artículos..."
        ):

            resultados = buscar_documentos(
                pregunta,
                cantidad=2
            )

            contexto = obtener_contexto(
                resultados
            )

            respuesta = generar_respuesta(
                pregunta,
                contexto
            )

        st.success("Respuesta generada")

        st.subheader("Respuesta")

        st.write(respuesta)

        st.divider()

        st.subheader(
            "Artículos utilizados"
        )

        documentos = resultados["documents"][0]
        metadatos = resultados["metadatas"][0]

        for i in range(len(documentos)):

            with st.expander(
                f"Artículo {i+1}"
            ):

                st.write(
                    "**Título**"
                )
                st.write(
                    metadatos[i]["titulo"]
                )

                st.write(
    "**Autores**"
)
            st.write(
                metadatos[i].get(
                    "autores",
                    "No disponible"
                )
            )

            st.write(
                "**Revista**"
            )
            st.write(
                metadatos[i].get(
                    "journal",
                    "No disponible"
                )
            )

            st.write(
                "**PMID**"
            )
            st.write(
                metadatos[i].get(
                    "pmid",
                    "No disponible"
                )
            )

            st.write(
                 "**Resumen**"
             )
            st.write(
                documentos[i]
            )