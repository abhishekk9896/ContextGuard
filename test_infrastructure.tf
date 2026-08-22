# Azure Storage Account with public access enabled
resource "azurerm_storage_account" "storage" {
  name                     = "devstorageacc2026"
  resource_group_name      = "rg-contextguard-dev"
  location                 = "East US"
  account_tier             = "Standard"
  account_replication_type = "LRS"

  allow_nested_items_to_be_public = true # Security finding: Public access allowed
}