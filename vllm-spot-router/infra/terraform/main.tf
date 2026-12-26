resource "azurerm_resource_group" "rg" {
  name     = "rg-${var.prefix}-dev"
  location = var.location
}

resource "azurerm_kubernetes_cluster" "aks" {
  name                = "aks-${var.prefix}-dev"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  dns_prefix          = "${var.prefix}-dns"

  default_node_pool {
    name       = "syspool"
    node_count = var.sys_node_count
    vm_size    = var.sys_vm_size
  }

  identity {
    type = "SystemAssigned"
  }
}

resource "azurerm_kubernetes_cluster_node_pool" "gpu_spot" {
  count                 = var.enable_gpu_pool ? 1 : 0
  name                  = "gpuspot"
  kubernetes_cluster_id = azurerm_kubernetes_cluster.aks.id
  vm_size               = var.gpu_vm_size
  priority              = "Spot"
  eviction_policy       = "Delete"
  spot_max_price        = -1
  mode                  = "User"
  min_count             = 0
  max_count             = 1
  auto_scaling_enabled  = true

  node_taints = [
    "sku=gpu-spot:NoSchedule"
  ]
}