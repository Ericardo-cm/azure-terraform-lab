import os
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from openai import AzureOpenAI

#Se configuran las credenciales en el entorno producto bajo Zero Trust
#se cargan desde varibale de entorno seguras (.env) o azure key vaules
AZURE_OPENAI_ENDPONIT = "https://oai-lab-dev-01.openai.azure.com/"
AZURE_OPENAI_KEY = os.environ.get("AZURE_OPENAI_KEY")#LLAVE PRIMARIA
AZURE_OPENAI_DEPLOYMENT= "gpt-5-mini" #Nombre del deployment de Azure OpenAI

SEARCH_ENDPOINT = "https://srch-rag-lab-dev-01.search.windows.net"
SEARCH_KEY = os.environ.get("SEARCH_KEY") #LLAVE PRIMARIA
INDEX_NAME = "index-documentos-rag" 

#cliente oficiales

print("[INFO] Inicializando cliente de Azure OpenAI...")
openai_client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPONIT,
    api_key=AZURE_OPENAI_KEY,
    api_version="2024-06-01-preview" #version de api compatible
)

search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=INDEX_NAME,
    credential=AzureKeyCredential(SEARCH_KEY)
)

# funcion de recuperacion 

def buscar_fragmentos_relevantes(query: str, top_k: int =3 ):
    """
    Buscar en azure ia search los fragmentos de docuemtnosmas parecidos
     a la pregunta del usuario"""

    print(stdout_msg := f"[Buscando] consultando fragmento para : '{query}'...")

    #busqueda hibrida en azure search
    results = search_client.search(search_text=query, top=top_k)

    contexto =""
    for result in results:
        #se extrae el contenido recuperado de la bsuqueda
        contexto += f"\n- {result.get('content', '')}"

    return contexto

# funcion del agente de generacion segura

def preguntar_al_agente(pregunta: str):
    """
    combina el contexto recuperado con un prompt estricto
     para evitar alucinanciones en gpt-5-mini"""

    #paso : recuperar contexto de los documentos en azure ia search
    contexto_documentos = buscar_fragmentos_relevantes(pregunta)

    if not contexto_documentos.strip():
        return "No se encontraron documentos relevantes para la pregunta."

    #sgundo paso: definicion prom cero alucinaciones

    system_prompt =(

        "Eres un asistente corporativo de inteligencia artificial altamente seguro y preciso. "
        "Tu única fuente de verdad son los fragmentos de documentos proporcionados a continuación.\n"
        "Reglas estrictas:\n"
        "1. Responde a la pregunta utilizando exclusivamente la información del contexto.\n"
        "2. Si la respuesta no se encuentra en el contexto, debes responder exactamente: "
        "'No dispongo de información en los documentos internos para responder a esta pregunta.'\n"
        "3. Nunca inventes datos, fechas o cifras."
    )
    user_prompt = f"""
        Contexto recuperado de los documentos:
        {contexto_documentos}

        Pregunta del usuario:
        {pregunta}
        """

    print("[GENERANDO] Enviando prompt blindado a gpt-5-mini...")

        # Paso C: Llamada al modelo gpt-5-mini a través de Azure OpenAI
    response = openai_client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.0 # Temperatura en 0 para máxima determinismo y evitar creatividad indeseada
        )

    return response.choices[0].message.content

    # ==========================================
    # 5. EJECUCIÓN DE PRUEBA
    # ==========================================
if __name__ == "__main__":
        pregunta_usuario = "¿Cuáles son las políticas de seguridad de la información actualizadas?"
        
        respuesta_final = preguntar_al_agente(pregunta_usuario)
        
        print("\n================ RESPUESTA DEL AGENTE ================")
        print(respuesta_final)
        print("========================================================")