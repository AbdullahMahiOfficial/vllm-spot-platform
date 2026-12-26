variable "prefix" {
  type        = string
  default     = "vllm-rt"
  description = "Short prefix for resources"
}

variable "location" {
  type        = string
  default     = "centralindia"
  description = "CPU control-plane region (GPU quota is currently 0 in SEA & IN)"
}

variable "sys_node_count" {
  type    = number
  default = 1
}

variable "sys_vm_size" {
  type    = string
  default = "Standard_D4s_v5"
}

variable "enable_gpu_pool" {
  type        = bool
  default     = false
  description = "Keep false until NC/T4/A100 quota > 0"
}

variable "gpu_vm_size" {
  type    = string
  default = "Standard_NC4as_T4_v3"
}