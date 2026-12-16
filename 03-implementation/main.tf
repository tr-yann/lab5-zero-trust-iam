terraform {
  required_providers {
    keycloak = {
      source  = "mrparkers/keycloak"
      version = "4.4.0"
    }
  }
}

provider "keycloak" {
  client_id     = var.keycloak_client_id
  client_secret = var.keycloak_client_secret
  url           = var.keycloak_url
}

resource "keycloak_group" "helpdesk" {
  realm_id = "master"
  name     = "Helpdesk_Group"
}

resource "keycloak_group" "admin" {
  realm_id = "master"
  name     = "Admin_Group"
}

resource "keycloak_user" "john_doe" {
  realm_id = "master"
  username = "john.doe"
  enabled  = true

  initial_password {
    value     = var.initial_user_password
    temporary = true
  }
}

resource "keycloak_user_groups" "john_groups" {
  realm_id = "master"
  user_id  = keycloak_user.john_doe.id
  group_ids = [
    keycloak_group.helpdesk.id,
    keycloak_group.admin.id
  ]
}
