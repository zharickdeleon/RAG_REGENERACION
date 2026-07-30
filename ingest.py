from Bio import Entrez
from Bio import Medline
import os
import json


# Configuración PubMed
Entrez.email = "zharicklinnethdeleonmartinez@gmail.com"


# Carpeta donde guardaremos artículos
DATA_PATH = "data/pubmed"

os.makedirs(DATA_PATH, exist_ok=True)


def buscar_articulos(consulta, cantidad=10):
    """
    Busca artículos en PubMed
    """

    handle = Entrez.esearch(
        db="pubmed",
        term=consulta,
        retmax=cantidad
    )

    resultado = Entrez.read(handle)

    return resultado["IdList"]



def descargar_articulos(ids):
    """
    Descarga información de artículos
    """

    handle = Entrez.efetch(
        db="pubmed",
        id=",".join(ids),
        rettype="medline",
        retmode="text"
    )

    registros = Medline.parse(handle)

    articulos = []

    for registro in registros:

        articulo = {
            "pmid": registro.get("PMID"),
            "titulo": registro.get("TI"),
            "abstract": registro.get("AB"),
            "autores": registro.get("AU"),
            "journal": registro.get("JT")
        }

        articulos.append(articulo)

    return articulos



def guardar_articulos(articulos):

    archivo = os.path.join(
        DATA_PATH,
        "articulos.json"
    )

    with open(
        archivo,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            articulos,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(f"Guardados {len(articulos)} artículos")



if __name__ == "__main__":

    consulta = (
        "cartilage regeneration "
        "AND biomaterials"
    )

    ids = buscar_articulos(
        consulta,
        cantidad=10
    )


    print("Artículos encontrados:")
    print(ids)


    articulos = descargar_articulos(ids)


    guardar_articulos(articulos)