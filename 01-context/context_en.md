[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Zero Trust IAM Environment

## Business Problem
The company has historically relied on VPNs and firewalls. Once inside the network, users have too much freedom. Following a DORA and NIS2 audit, the Board mandates a Zero Trust strategy. Identity must become the new control plane. 

## Regulatory and Compliance Constraints
- **NIST SP 800-207**: Zero Trust Architecture (never trust, always verify, assume breach).
- **ISO 27001 Annex A.5.15 & A.8.2**: Access control and privileged access rights.
- **NIS2 Article 21(2)(a)**: Technical and organizational measures for access control.
- **DORA Article 9**: Protection and prevention (identity management).

## Success Criteria
1. **Identity Provider:** A working Keycloak instance running locally.
2. **Provisioning:** Terraform scripts that create specific user groups (e.g., `Helpdesk`, `Finance`) and role mappings.
3. **Least Privilege:** A clear demonstration of a user being granted excessive privileges (simulating a mistake).
4. **Detection:** A Python script that queries the Keycloak API, detects users with both high-privilege (e.g., `Admin`) and low-privilege (e.g., `Helpdesk`) roles simultaneously, and outputs a report.

