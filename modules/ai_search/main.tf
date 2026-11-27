resource "azurerm_search_service" "ai_search" {
  name                = var.nombre_ai
  resource_group_name = var.nombre_rg
  location            = var.ubicacion
  
  # El nivel de servicio (SKU): "standard" o "free" para laboratorios
  sku                 = "basic"
  # Cantidad de réplicas y particiones para escalar la búsqueda vectorial
  replica_count       = 1
  partition_count     = 1
  
  # Seguridad Zero Trust: podemos deshabilitar el acceso público si usaremos Private Endpoints
  public_network_access_enabled = true 
}