[Lire en Français](context_fr.md) | English Version

# Context: Zero Trust IAM Environment

## Business Problem
A regulated financial entity is moving away from implicit trust based on network location. VPNs and firewalls remain useful, but being connected to the corporate network must not grant broad access. The Board has mandated a Zero Trust programme in which identity, device posture, context and least privilege inform access decisions.

## Regulatory and Compliance Constraints
- **NIST SP 800-207:** Zero Trust Architecture; no implicit trust based solely on network location.
- **ISO/IEC 27001:2022 Annex A.5.15 and A.8.2:** Access control and privileged access rights.
- **NIS2 Article 21(2)(i):** Human-resources security, access-control policies and asset management, where NIS2 applies.
- **NIS2 Article 21(2)(j):** Multi-factor authentication or continuous authentication and secured communications, where applicable.
- **DORA Article 9:** Protection and prevention measures, including identity and access controls, for financial entities within DORA's scope.

## Success Criteria
1. **Identity Provider:** A Keycloak instance runs locally for the lab.
2. **Provisioning:** Terraform creates defined user groups (for example, `Helpdesk` and `Finance`) and role mappings.
3. **Least Privilege:** A controlled test demonstrates excessive privilege assignment as an intentional test case.
4. **Detection:** A Python script queries the Keycloak API, detects users with conflicting high- and low-privilege roles (for example, `Admin` and `Helpdesk`) and produces a report.

This is a lab scenario, not a legal determination of an organisation's regulatory scope.
