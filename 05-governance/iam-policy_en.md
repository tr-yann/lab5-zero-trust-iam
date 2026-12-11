[🇫🇷 Lire en Français](iam-policy_fr.md) | 🇬🇧 English Version

# Identity and Access Management (IAM) Policy

## 1. Purpose
To define the rules for granting, monitoring, and revoking access to company systems, aligning with NIST SP 800-207 and ISO 27001 A.5.15.

## 2. Principle of Least Privilege
- Users must only be granted the minimum level of access necessary to perform their job functions.
- Access is role-based (RBAC). Users are assigned to groups, not individual permissions.

## 3. Segregation of Duties (SoD)
- A single user must not have both administrative (Admin) and operational (Helpdesk) access to the same system.
- The Python `privilege_scanner.py` is the automated control that enforces this policy.

## 4. Access Review
- Access rights are reviewed quarterly. Any dormant accounts (no login for 90 days) are disabled automatically.

