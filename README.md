# Azure OpenAI RAG Infrastructure as Code (`azure-openai-rag-iac`)

Despliegue modular de una arquitectura de **Generación Aumentada por Recuperación (RAG)** en Microsoft Azure utilizando **Terraform**, bajo principios de seguridad **Zero Trust** y control de costos **FinOps**, junto con scripts en **Python** para la indexación y consulta de documentos internos sin alucinaciones.

---

## Arquitectura Desplegada

El proyecto aprovisiona de forma automatizada e independiente los siguientes componentes en la región `eastus` dentro del grupo de recursos `rg-laboratorio-modular-dev`:

* **Red y Conectividad Privada:** Virtual Network (`vnet-laboratorio-ia-dev`) con subredes dedicadas y **Private Endpoint** para aislar el tráfico hacia Azure OpenAI.
* **Inteligencia Artificial Generativa:** Cuenta de **Azure OpenAI** (`oai-lab-dev-01`) con despliegue del modelo `gpt-5-mini`.
* **Búsqueda e Indexación Semántica:** Servicio **Azure AI Search** (`srch-rag-lab-dev-01`) con el índice `index-documentos-rag` para recuperación de fragmentos relevantes.
* **Almacenamiento Seguro:** Cuenta de **Azure Blob Storage** (`stgdataragdev01`) con contenedor privado (`documentos-rag`) para el resguardo de documentos fuente.

---

## Enfoque de Seguridad (Zero Trust) y FinOps

* **Control de Exposición Pública:** Gestión controlada del parámetro `public_network_access_enabled` durante operaciones del plano de control y bloqueo de acceso público innecesario en almacenamiento y servicios de IA.
* **Gestión Segura de Credenciales:** Eliminación total de secretos en el código fuente; las claves de acceso (`AZURE_OPENAI_KEY` y `SEARCH_KEY`) se inyectan exclusivamente mediante variables de entorno en tiempo de ejecución.
* **Optimización de Costos (FinOps):** Selección de SKUs ajustados a entornos de prueba y destrucción controlada de toda la infraestructura al finalizar las validaciones mediante `terraform destroy` para garantizar costo cero en reposo.

---

## Estructura del Proyecto

```text
azure-openai-rag-iac/
├── modulos/                  # Módulos reutilizables de Terraform (Red, OpenAI, Storage, AI Search)
├── main.tf                   # Orquestación principal de los módulos
├── variables.tf              # Definición de variables de entrada
├── outputs.tf                # Salidas de endpoints e identificadores de recursos
├── cargar_documentos.py      # Script en Python para cargar documentos de prueba en Azure AI Search
├── rag_agent.py              # Agente RAG con prompt blindado (temperature = 0.0) contra alucinaciones
├── .gitignore                # Exclusión de estados (.tfstate), .terraform/ y variables locales (.env)
└── README.md                 # Documentación del laboratorio