import os
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

SEARCH_ENDPOINT = "https://srch-rag-lab-dev-01.search.windows.net"
SEARCH_KEY = os.getenv("SEARCH_KEY")
INDEX_NAME = "index-documentos-rag"

client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=INDEX_NAME,
    credential=AzureKeyCredential(SEARCH_KEY)
)

documentos_prueba = [
    {
        "id": "1",
        "content": (
            "Las políticas de seguridad de la información exigen autenticación multifactor (MFA), "
            "cifrado en tránsito con TLS 1.2 o superior, acceso bajo principio de mínimo privilegio "
            "y revisión periódica de permisos."
        )
    },
    {
        "id": "2",
        "content": (
            "Los recursos en la nube deben desplegarse mediante infraestructura como código con Terraform, "
            "mantener el acceso público deshabilitado cuando no sea necesario y aplicar prácticas FinOps "
            "apagando o destruyendo entornos de laboratorio al finalizar las pruebas."
        )
    }
]

resultado = client.upload_documents(documents=documentos_prueba)
print("Documentos cargados:", [r.succeeded for r in resultado])