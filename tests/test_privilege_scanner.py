import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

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
