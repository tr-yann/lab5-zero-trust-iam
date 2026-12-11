terraform {
  required_providers {
    keycloak = {
      source  = "mrparkers/keycloak"
      version = "4.4.0"
    }
  }
}

provider "keycloak" {
  client_id = "admin-cli"
  username  = "admin"
  password  = "admin"
  url       = "http://localhost:8080"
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
    value     = "P@ssw0rd123!"
    temporary = false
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