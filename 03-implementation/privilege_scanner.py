import requests
import json
import sys

KEYCLOAK_URL = "http://localhost:8080"
REALM = "master"
ADMIN_USER = "admin"
ADMIN_PASS = "admin"

def get_admin_token():
    url = f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/token"
    payload = {
        "client_id": "admin-cli",
        "username": ADMIN_USER,
        "password": ADMIN_PASS,
        "grant_type": "password"
    }
    response = requests.post(url, data=payload)
    if response.status_code == 200:
        return response.json().get("access_token")
    else:
        print("Failed to authenticate to Keycloak.")
        sys.exit(1)

def scan_privilege_creep(token):
    headers = {"Authorization": f"Bearer {token}"}
    groups_url = f"{KEYCLOAK_URL}/admin/realms/{REALM}/groups"
    groups_res = requests.get(groups_url, headers=headers).json()
    group_map = {g["name"]: g["id"] for g in groups_res}
    
    if "Admin_Group" not in group_map or "Helpdesk_Group" not in group_map:
        print("Required groups not found. Ensure Terraform has been applied.")
        return

    admin_group_id = group_map["Admin_Group"]
    helpdesk_group_id = group_map["Helpdesk_Group"]

    users_url = f"{KEYCLOAK_URL}/admin/realms/{REALM}/users"
    users_res = requests.get(users_url, headers=headers).json()

    findings = []

    for user in users_res:
        user_groups_url = f"{KEYCLOAK_URL}/admin/realms/{REALM}/users/{user['id']}/groups"
        user_groups = requests.get(user_groups_url, headers=headers).json()
        user_group_ids = [g["id"] for g in user_groups]
        
        if admin_group_id in user_group_ids and helpdesk_group_id in user_group_ids:
            findings.append(user["username"])

    print("\n--- IAM Privilege Creep Scan Report ---")
    if findings:
        print(f"WARNING: Found {len(findings)} user(s) with excessive privileges.")
        for user in findings:
            print(f" - {user} is in BOTH Admin_Group and Helpdesk_Group.")
        print("\nRemediation: Remove the user from Helpdesk_Group immediately.")
    else:
        print("SUCCESS: No privilege creep detected. Least privilege is enforced.")
    print("---------------------------------------\n")

if __name__ == "__main__":
    print("Connecting to Keycloak...")
    admin_token = get_admin_token()
    print("Authenticated. Starting scan...")
    scan_privilege_creep(admin_token)