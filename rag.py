import chromadb

from sentence_transformers import SentenceTransformer


# Ruta de la base vectorial
CHROMA_PATH = "chroma_db"


# Modelo de embeddings
modelo = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Conectar con Chroma
cliente = chromadb.PersistentClient(
    path=CHROMA_PATH
)


coleccion = cliente.get_collection(
    name="regeneracion"
)



def buscar_documentos(pregunta, cantidad=3):
    """
    Busca artículos relacionados
    """

    # Convertir pregunta a vector
    vector_pregunta = modelo.encode(
        pregunta
    ).tolist()


    resultados = coleccion.query(
        query_embeddings=[
            vector_pregunta
        ],
        n_results=cantidad
    )


    return resultados



def mostrar_resultados(resultados):

    documentos = resultados["documents"][0]
    metadatos = resultados["metadatas"][0]

    for i in range(len(documentos)):

        print("=" * 70)

        print(f"Artículo {i+1}")

        print(f"Título : {metadatos[i].get('titulo','')}")

        print(f"PMID   : {metadatos[i].get('pmid','')}")

        print("\nResumen:\n")

        print(documentos[i][:600])

        print()



if __name__ == "__main__":


    pregunta = (
        "¿Qué biomateriales se utilizan "
        "para regenerar cartílago?"
    )


    resultados = buscar_documentos(
        pregunta
    )


    mostrar_resultados(
        resultados
    )

def obtener_contexto(resultados):
    """
    Construye un contexto estructurado para el LLM.
    """

    documentos = resultados["documents"][0]
    metadatos = resultados["metadatas"][0]

    contexto = ""

    for i in range(len(documentos)):

        contexto += f"""
=========================================
ARTÍCULO {i+1}

Título:
{metadatos[i].get("titulo", "Sin título")}

PMID:
{metadatos[i].get("pmid", "No disponible")}

Contenido:
{documentos[i]}

"""

    return contexto
