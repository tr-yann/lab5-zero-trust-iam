[🇫🇷 Lire en Français](runbook_fr.md) | 🇬🇧 English Version

# Operational Runbook: IAM Access Reviews

## 1. Automated Scanning
- Run `python privilege_scanner.py` weekly via a cron job or CI/CD pipeline.
- Any user found in both a privileged and standard group must be investigated immediately.

## 2. Manual Access Review (Quarterly)
- Export the list of all users and their assigned groups from Keycloak.
- Send the list to department managers for approval.
- Revoke any access that is no longer required (least privilege).

## 3. Privilege Escalation Process
- If a user requires temporary Admin access, they must request it via a ticket.
- Access is granted via a "Just-In-Time" (JIT) role with a maximum duration of 24 hours.
- The automated scanner runs daily to ensure JIT roles are not left active.

