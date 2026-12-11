[🇫🇷 Lire en Français](iam-architecture_fr.md) | 🇬🇧 English Version

# Zero Trust IAM Architecture

## 1. The Core Philosophy
Under the NIST SP 800-207 Zero Trust model, we must "never trust, always verify" and "assume breach." In this lab, we focus on the identity plane: the network location no longer grants access. Identity, context, and least privilege are the new perimeter.

## 2. Component Design

### Keycloak (Identity Provider)
- **Role:** Centralized Identity Provider (IdP) using OpenID Connect (OIDC).
- **Deployment:** Local Docker container.
- **Rationale:** Simulates an enterprise IdP (like Entra ID or Okta) without cloud costs.

### Terraform (Provisioning)
- **Role:** Infrastructure as Code (IaC) for identity.
- **Rationale:** Creates users, groups, and role mappings deterministically. In a real Zero Trust environment, human error in access provisioning is the biggest risk. IaC prevents manual clicking errors and provides an audit trail.

### Python (Governance Scanner)
- **Role:** Automated compliance checking.
- **Rationale:** Access reviews are often manual and infrequent. An automated script acts as a Continuous Control Monitoring (CCM) tool, querying the Keycloak API to detect "privilege creep."

## 3. The Threat Model (Privilege Creep)
The most common identity threat is "privilege creep." A user joins as a Helpdesk technician, then moves to Finance, but their old Helpdesk roles are never revoked. 

We will simulate this exact scenario in Terraform:
- We will create a `Helpdesk_Group` and an `Admin_Group`.
- We will create a user named `john.doe`.
- We will intentionally assign `john.doe` to BOTH groups, simulating a provisioning error.
- The Python scanner will be tasked with finding this exact violation.

