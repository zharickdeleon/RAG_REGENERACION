import json
import os
import chromadb

from sentence_transformers import SentenceTransformer


# Rutas
ARTICULOS_PATH = "data/pubmed/articulos.json"
CHROMA_PATH = "chroma_db"


# Modelo de embeddings
modelo = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Crear cliente ChromaDB
cliente = chromadb.PersistentClient(
    path=CHROMA_PATH
)


# Crear colección
coleccion = cliente.get_or_create_collection(
    name="regeneracion"
)


def cargar_articulos():

    with open(
        ARTICULOS_PATH,
        "r",
        encoding="utf-8"
    ) as archivo:

        return json.load(archivo)



def preparar_texto(articulo):

    titulo = articulo.get(
        "titulo",
        ""
    )

    abstract = articulo.get(
        "abstract",
        ""
    )

    texto = f"""
    Titulo:
    {titulo}

    Resumen:
    {abstract}
    """

    return texto



def crear_embeddings():

    articulos = cargar_articulos()


    for i, articulo in enumerate(articulos):

        texto = preparar_texto(
            articulo
        )


        vector = modelo.encode(
            texto
        ).tolist()


        coleccion.add(

            ids=[
                articulo["pmid"]
            ],

            embeddings=[
                vector
            ],

            documents=[
                texto
            ],

            metadatas=[
                {
                    "pmid": articulo.get("pmid", ""),
                    "titulo": articulo.get("titulo", ""),
                    "journal": articulo.get("journal", ""),
                    "autores": ", ".join(
                        articulo.get("autores", [])
                    )
                }
            ]
        )


        print(
            f"Procesado {i+1}/{len(articulos)}"
        )



if __name__ == "__main__":

    crear_embeddings()

    print(
        "Base vectorial creada correctamente"
    )