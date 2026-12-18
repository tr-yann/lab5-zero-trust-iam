[Lire en Français](iam-architecture_fr.md) | English Version

# Zero Trust IAM Architecture

## 1. Core principles
NIST SP 800-207 describes Zero Trust as an approach that removes implicit trust based on network location. Access decisions should be explicit, context-aware and continuously reassessed where appropriate. This lab focuses on the identity plane; it does not implement a complete enterprise Zero Trust architecture.

## 2. Component design

### Keycloak (identity provider)
- **Role:** Central identity provider using OpenID Connect (OIDC).
- **Deployment:** Local Docker container for the training environment.
- **Rationale:** Simulates selected enterprise identity-provider functions without requiring a cloud subscription. It is not a substitute for production identity governance or resilience controls.

### Terraform (identity provisioning)
- **Role:** Infrastructure as Code (IaC) for repeatable provisioning of selected identity objects and role mappings.
- **Rationale:** Version-controlled configuration can improve repeatability, reviewability and traceability. It does not eliminate provisioning errors: incorrect code, excessive permissions, state exposure, drift and failed revocation remain risks. Changes require peer review, plan inspection, controlled execution and reconciliation with the identity provider.

### Python (governance scanner)
- **Role:** Demonstration of automated access-control checks against the Keycloak API.
- **Rationale:** A scripted review can identify selected policy violations between scheduled manual reviews. It is a supporting control, not a replacement for accountable access certification, joiner/mover/leaver processes or privileged-access monitoring.

## 3. Threat scenario: privilege accumulation
A user changes roles, for example from Helpdesk to Finance, but access from the previous role is not revoked. The resulting accumulation of permissions may violate least privilege and separation-of-duties requirements.

The lab simulates this scenario in Terraform:
- Create a **Helpdesk_Group** and an **Admin_Group**.
- Create a test user named **john.doe**.
- Intentionally assign the test user to both groups to represent a provisioning-policy violation.
- Run the Python scanner to detect the unexpected membership.

The seeded membership is test data. Do not reuse the example account or intentionally conflicting assignments in a production identity environment.
