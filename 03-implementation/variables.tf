variable "keycloak_url" {
  description = "Base URL of the authorised Keycloak lab instance."
  type        = string
  default     = "http://localhost:8080"
}

variable "keycloak_client_id" {
  description = "Dedicated confidential client with a least-privilege service account."
  type        = string
  default     = "terraform-admin"
}

variable "keycloak_client_secret" {
  description = "Client secret for the dedicated Terraform service account. Supply through TF_VAR_keycloak_client_secret."
  type        = string
  sensitive   = true
  nullable    = false
}

variable "initial_user_password" {
  description = "One-time initial password for the synthetic lab user. Supply through TF_VAR_initial_user_password."
  type        = string
  sensitive   = true
  nullable    = false

  validation {
    condition     = length(var.initial_user_password) >= 16
    error_message = "The synthetic lab user's initial password must contain at least 16 characters."
  }
}
