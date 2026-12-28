[Lire en Français](runbook_fr.md) | English Version

# Operational Runbook: IAM Access Reviews

## 0. Scanner authentication and prerequisites

Use a dedicated confidential Keycloak client with service accounts enabled. Assign only the realm-management roles required to query users and groups (for example, query-users, view-users and query-groups); do not grant full realm administration.

Set the scanner configuration in the execution environment:

```bash
export KEYCLOAK_URL="https://keycloak.example.test"
export KEYCLOAK_REALM="security"
export KEYCLOAK_CLIENT_ID="iam-audit"
export KEYCLOAK_CLIENT_SECRET="<secret from the approved secret store>"
```

The scanner uses the OAuth2 client-credentials grant by default. Keep TLS certificate verification enabled and trust the issuing CA. The admin-cli password grant is disabled unless KEYCLOAK_ALLOW_PASSWORD_GRANT=true is explicitly set for an isolated local exercise. Do not use that fallback in scheduled or production scans.

The scanner currently checks membership conflicts between the exact Keycloak groups Admin_Group and Helpdesk_Group. Confirm these group names and the scanner service account's read permissions before scheduling the job.



## 1. Automated Scanning
- Run `python privilege_scanner.py` weekly via a cron job or CI/CD pipeline.
- Any user found in both a privileged and standard group must be investigated immediately.

## 2. Manual Access Review (Quarterly)
- Export the list of all users and their assigned groups from Keycloak.
- Send the list to department managers for approval.
- Revoke any access that is no longer required (least privilege).

## 3. Privilege Escalation Process
For an organisation adopting this runbook, temporary privileged access should be requested through an approved ticket or access workflow, with a named approver, business justification, time limit and monitoring. A 24-hour maximum may be selected as an internal target where appropriate.

The current repository scanner does not provision JIT access, enforce expiry or check active JIT roles. Implement and test those capabilities separately before describing them as automated controls. Verify revocation through the identity provider and retain the evidence.


