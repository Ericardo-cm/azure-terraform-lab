resource "azurerm_storage_account" "storage" {
    name                          = var.nombre_storage
    resource_group_name           = var.nombre_rg
    location                      = var.ubicacion

    # Atributos directos obligatorios para la cuenta de almacenamiento
    account_tier                  = "Standard"
    account_replication_type      = "LRS"
    account_kind                  = "StorageV2"

    # Seguridad Zero Trust: bloquea el acceso anónimo
public_network_access_enabled = true # Cámbialo temporalmente a true para el deploy
} 

resource "azurerm_storage_container" "container" {
    name        = "documentos-rag" # Cambiado de var.documentos-rag a un valor fijo
    storage_account_name  = azurerm_storage_account.storage.name
    container_access_type = "private"
}