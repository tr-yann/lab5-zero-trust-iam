"""Detect users assigned to conflicting Keycloak administrative groups.

Configuration is supplied through environment variables; no default credentials
are embedded in the repository. This lab uses the Keycloak admin-cli password
grant for demonstration only. Prefer a dedicated least-privilege service
account/client credential flow in production.
"""
from __future__ import annotations

import os
import sys
from typing import Any

import requests

TIMEOUT_SECONDS = 10


def _configuration() -> tuple[str, str, dict[str, str]]:
    base_url = os.getenv("KEYCLOAK_URL", "http://localhost:8080").rstrip("/")
    realm = os.getenv("KEYCLOAK_REALM", "master")
    client_id = os.getenv("KEYCLOAK_CLIENT_ID")
    client_secret = os.getenv("KEYCLOAK_CLIENT_SECRET")
    if client_id and client_secret:
        payload = {
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": "client_credentials",
        }
        return base_url, realm, payload

    # Password grant is retained only as an explicit local-lab fallback.
    username = os.getenv("KEYCLOAK_ADMIN_USER")
    password = os.getenv("KEYCLOAK_ADMIN_PASSWORD")
    if username and password and os.getenv("KEYCLOAK_ALLOW_PASSWORD_GRANT") == "true":
        return base_url, realm, {
            "client_id": "admin-cli",
            "username": username,
            "password": password,
            "grant_type": "password",
        }
    raise RuntimeError(
        "Set KEYCLOAK_CLIENT_ID and KEYCLOAK_CLIENT_SECRET for service-account "
        "authentication. The local password grant requires KEYCLOAK_ALLOW_PASSWORD_GRANT=true."
    )

def _request_json(method: str, url: str, **kwargs: Any) -> Any:
    response = requests.request(method, url, timeout=TIMEOUT_SECONDS, **kwargs)
    response.raise_for_status()
    return response.json()


def get_admin_token() -> str:
    base_url, realm, payload = _configuration()
    result = _request_json(
        "POST",
        f"{base_url}/realms/{realm}/protocol/openid-connect/token",
        data=payload,
    )
    token = result.get("access_token") if isinstance(result, dict) else None
    if not token:
        raise RuntimeError("Keycloak token response did not contain access_token.")
    return token


def _fetch_all(url: str, headers: dict[str, str]) -> list[dict[str, Any]]:
    """Read Keycloak paginated resources without silently truncating the scan."""
    results: list[dict[str, Any]] = []
    first = 0
    page_size = 100
    while True:
        page = _request_json(
            "GET",
            url,
            headers=headers,
            params={"first": first, "max": page_size},
        )
        if not isinstance(page, list):
            raise RuntimeError(f"Unexpected paginated response from {url}.")
        if any(not isinstance(item, dict) for item in page):
            raise RuntimeError(f"Malformed item in paginated response from {url}.")
        results.extend(page)
        if len(page) < page_size:
            return results
        first += page_size


def find_privilege_creep(
    users: list[dict[str, Any]],
    memberships: dict[str, list[str]],
    admin_group_id: str,
    helpdesk_group_id: str,
) -> list[str]:
    """Return usernames that belong to both privileged and helpdesk groups."""
    findings = []
    for user in users:
        user_id = user.get("id")
        username = user.get("username")
        group_ids = memberships.get(str(user_id), [])
        if username and admin_group_id in group_ids and helpdesk_group_id in group_ids:
            findings.append(str(username))
    return findings


def scan_privilege_creep(token: str) -> list[str]:
    base_url, realm, _ = _configuration()
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
    realm_url = f"{base_url}/admin/realms/{realm}"
    groups = _fetch_all(f"{realm_url}/groups", headers)
    group_map = {g.get("name"): g.get("id") for g in groups}
    admin_id = group_map.get("Admin_Group")
    helpdesk_id = group_map.get("Helpdesk_Group")
    if not admin_id or not helpdesk_id:
        raise RuntimeError(
            "Required groups not found. Apply the lab IAM configuration first."
        )

    users = _fetch_all(f"{realm_url}/users", headers)
    memberships: dict[str, list[str]] = {}
    for user in users:
        user_id = user.get("id")
        if not user_id:
            continue
        user_groups = _fetch_all(f"{realm_url}/users/{user_id}/groups", headers)
        memberships[str(user_id)] = [
            str(group["id"]) for group in user_groups if group.get("id")
        ]

    findings = find_privilege_creep(users, memberships, str(admin_id), str(helpdesk_id))
    print("\n--- IAM Privilege Creep Scan Report ---")
    if findings:
        print(f"WARNING: Found {len(findings)} user(s) with excessive privileges.")
        for username in findings:
            print(f" - {username} belongs to BOTH Admin_Group and Helpdesk_Group.")
        print("Remediation: Review role necessity and remove conflicting access.")
    else:
        print("SUCCESS: No privilege creep detected.")
    print("---------------------------------------\n")
    return findings


if __name__ == "__main__":
    try:
        findings = scan_privilege_creep(get_admin_token())
    except (requests.RequestException, RuntimeError) as exc:
        print(f"ERROR: IAM scan could not complete: {exc}", file=sys.stderr)
        sys.exit(2)
    sys.exit(1 if findings else 0)
