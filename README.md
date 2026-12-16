# Lab 5: Zero Trust Identity and Access Management (IAM)

English Version (Scroll down for French Version)

## Business Problem
A mid-sized financial entity needs to migrate from a flat network perimeter to a Zero Trust architecture. The primary challenge is managing identity and access. The CISO requires a lab environment that demonstrates how to provision roles via Infrastructure as Code, enforce least privilege, and automatically detect "privilege creep" (users or systems accumulating too many permissions over time).

## Key Features
- **Identity Provider:** A local Keycloak instance deployed via Docker.
- **Infrastructure as Code:** Terraform configuration to provision users, groups, and roles.
- **Automated Governance:** A Python scanner that uses a least-privilege Keycloak service account through the client-credentials grant and detects conflicting group memberships. The admin-cli password grant is disabled unless explicitly enabled for a local demonstration.
- **Framework Alignment:** Mapped to NIST SP 800-207 (Zero Trust Architecture) and ISO 27001 Annex A.5.15 (Access Control).

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Zero Trust architecture and IAM design.
- `03-implementation/`: Docker Compose, Terraform, and the Python privilege scanner.
- `04-operations/`: Runbook for access reviews.
- `05-governance/`: Access control and IAM policy.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 5 : Gestion des Identités et des Accès (IAM) Zero Trust

## Le Problème Métier
Une entité financière de taille moyenne doit migrer d'un périmètre réseau plat vers une architecture Zero Trust. Le principal défi est la gestion des identités et des accès. Le CISO exige un environnement de laboratoire démontrant comment provisionner des rôles via l'Infrastructure as Code, appliquer le moindre privilège et détecter automatiquement la "dérive des privilèges" (users ou systèmes accumulant trop de permissions avec le temps).

## Fonctionnalités Clés
- **Fournisseur d'Identité :** Une instance locale de Keycloak déployée via Docker.
- **Infrastructure as Code :** Configuration Terraform pour provisionner les utilisateurs, groupes et rôles.
- **Gouvernance Automatisée :** Un scanner Python qui utilise un compte de service Keycloak à privilèges minimaux via le flux client-credentials et détecte les appartenances à des groupes incompatibles. Le flux par mot de passe admin-cli est désactivé, sauf activation explicite pour une démonstration locale.
- **Alignement avec les Frameworks :** Mappé à NIST SP 800-207 (Zero Trust Architecture) et ISO 27001 Annexe A.5.15 (Contrôle d'Accès).

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Architecture Zero Trust et conception IAM.
- `03-implementation/` : Docker Compose, Terraform et scanner de privilèges Python.
- `04-operations/` : Runbook pour les revues d'accès.
- `05-governance/` : Politique de contrôle d'accès et IAM.

</details>

## Phishing-resistant identity assurance / Assurance des identités résistantes à l'hameçonnage

- [Phishing-tool threat model and defensive validation (EN/FR)](https://github.com/tr-yann/lab3-detection-response-reporting/blob/main/docs/PHISHING_TOOL_DEFENSIVE_VALIDATION_EN_FR.md)

## AI-enabled threat and resilience assurance / Assurance des menaces et de la résilience

- [AI-enabled threat and resilience assurance (EN/FR)](docs/AI_ENABLED_THREAT_RESILIENCE_EN_FR.md)
