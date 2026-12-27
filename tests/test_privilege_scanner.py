import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

import privilege_scanner as scanner
from privilege_scanner import find_privilege_creep


def test_detects_user_with_conflicting_groups():
    users = [{"id": "u1", "username": "alice"}, {"id": "u2", "username": "bob"}]
    memberships = {"u1": ["admin", "helpdesk"], "u2": ["helpdesk"]}
    assert find_privilege_creep(users, memberships, "admin", "helpdesk") == ["alice"]


def test_no_finding_for_separate_least_privilege_memberships():
    users = [{"id": "u1", "username": "alice"}, {"id": "u2", "username": "bob"}]
    memberships = {"u1": ["admin"], "u2": ["helpdesk"]}
    assert find_privilege_creep(users, memberships, "admin", "helpdesk") == []


def test_missing_membership_does_not_create_false_positive():
    users = [{"id": "u1", "username": "alice"}]
    assert find_privilege_creep(users, {}, "admin", "helpdesk") == []


def test_paginated_keycloak_response_fails_closed_on_malformed_item(monkeypatch):
    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return [{"id": "valid"}, None]

    monkeypatch.setattr(scanner.requests, "request", lambda *args, **kwargs: FakeResponse())

    import pytest
    with pytest.raises(RuntimeError, match="Malformed item"):
        scanner._fetch_all("https://keycloak.example.test/admin/users", {"Authorization": "Bearer test"})


def test_uses_keycloak_service_account_client_credentials(monkeypatch):
    monkeypatch.setenv("KEYCLOAK_URL", "https://keycloak.example.test")
    monkeypatch.setenv("KEYCLOAK_REALM", "security")
    monkeypatch.setenv("KEYCLOAK_CLIENT_ID", "iam-audit")
    monkeypatch.setenv("KEYCLOAK_CLIENT_SECRET", "client-secret")
    captured = {}

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"access_token": "service-account-token"}

    def fake_request(method, url, **kwargs):
        captured.update(method=method, url=url, **kwargs)
        return FakeResponse()

    monkeypatch.setattr(scanner.requests, "request", fake_request)

    assert scanner.get_admin_token() == "service-account-token"
    assert captured["data"]["grant_type"] == "client_credentials"
    assert captured["data"]["client_id"] == "iam-audit"
    assert "username" not in captured["data"]


def test_password_grant_requires_explicit_local_lab_opt_in(monkeypatch):
    import pytest

    monkeypatch.delenv("KEYCLOAK_CLIENT_ID", raising=False)
    monkeypatch.delenv("KEYCLOAK_CLIENT_SECRET", raising=False)
    monkeypatch.setenv("KEYCLOAK_ADMIN_USER", "lab-admin")
    monkeypatch.setenv("KEYCLOAK_ADMIN_PASSWORD", "lab-password")
    monkeypatch.delenv("KEYCLOAK_ALLOW_PASSWORD_GRANT", raising=False)

    with pytest.raises(RuntimeError, match="KEYCLOAK_ALLOW_PASSWORD_GRANT"):
        scanner._configuration()


def test_terraform_uses_sensitive_service_account_and_user_password_variables():
    root = Path(__file__).resolve().parents[1]
    main_tf = (root / "03-implementation/main.tf").read_text(encoding="utf-8")
    variables_tf = (root / "03-implementation/variables.tf").read_text(encoding="utf-8")

    assert 'client_id     = var.keycloak_client_id' in main_tf
    assert 'client_secret = var.keycloak_client_secret' in main_tf
    assert 'value     = var.initial_user_password' in main_tf
    assert 'password  = "admin"' not in main_tf
    assert 'P@ssw0rd123!' not in main_tf
    assert 'sensitive   = true' in variables_tf
    assert 'nullable    = false' in variables_tf



def test_keycloak_compose_requires_unique_credentials_and_loopback_binding():
    root = Path(__file__).resolve().parents[1]
    compose = (root / "03-implementation/docker-compose.yml").read_text(encoding="utf-8")
    assert "${KEYCLOAK_ADMIN:?" in compose
    assert "${KEYCLOAK_ADMIN_PASSWORD:?" in compose
    assert "127.0.0.1:8080:8080" in compose
    assert "KEYCLOAK_ADMIN_PASSWORD: admin" not in compose
    assert '"8080:8080"' not in compose
