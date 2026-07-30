from ollama import chat


def generar_respuesta(pregunta, contexto):

    prompt = f"""

Eres un investigador experto en medicina regenerativa.

Responde utilizando únicamente el contexto científico proporcionado.

Si la información no aparece en los artículos,
indica que no está disponible.

Pregunta:
{pregunta}


Artículos científicos:

{contexto}


Genera una respuesta estructurada:

1. Explicación del concepto.
2. Biomateriales encontrados.
3. Ventajas.
4. Limitaciones.
5. Evidencia científica disponible.

"""


    response = chat(
        model="llama3.2:3b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        options={
            "temperature":0.2
        }
    )


    return response["message"]["content"]