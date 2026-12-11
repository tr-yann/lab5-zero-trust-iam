# Lab 5: Zero Trust Identity and Access Management (IAM)

🇬🇧 English Version (Scroll down for 🇫🇷 French Version)

## Business Problem
A mid-sized financial entity needs to migrate from a flat network perimeter to a Zero Trust architecture. The primary challenge is managing identity and access. The CISO requires a lab environment that demonstrates how to provision roles via Infrastructure as Code, enforce least privilege, and automatically detect "privilege creep" (users or systems accumulating too many permissions over time).

## Key Features
- **Identity Provider:** A local Keycloak instance deployed via Docker.
- **Infrastructure as Code:** Terraform configuration to provision users, groups, and roles.
- **Automated Governance:** A Python script that connects to the Keycloak API and scans for over-privileged accounts (violations of least privilege).
- **Framework Alignment:** Mapped to NIST SP 800-207 (Zero Trust Architecture) and ISO 27001 Annex A.5.15 (Access Control).

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Zero Trust architecture and IAM design.
- `03-put in placeation/`: Docker Compose, Terraform, and the Python privilege scanner.
- `04-operations/`: Runbook for access reviews.
- `05-governance/`: Access control and IAM policy.

---

<details>
<summary><b>🇫🇷 Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 5 : Gestion des Identités et des Accès (IAM) Zero Trust

## Le Problème Métier
Une entité financière de taille moyenne doit migrer d'un périmètre réseau plat vers une architecture Zero Trust. Le principal défi est la gestion des identités et des accès. Le CISO exige un environnement de laboratoire démontrant comment provisionner des rôles via l'Infrastructure as Code, appliquer le moindre privilège et détecter automatiquement la "dérive des privilèges" (users ou systèmes accumulant trop de permissions avec le temps).

## Fonctionnalités Clés
- **Fournisseur d'Identité :** Une instance locale de Keycloak déployée via Docker.
- **Infrastructure as Code :** Configuration Terraform pour provisionner les utilisateurs, groupes et rôles.
- **Gouvernance Automatisée :** Un script Python qui se connecte à l'API Keycloak et scanne les comptes sur-privilégiés (violations du moindre privilège).
- **Alignement avec les Frameworks :** Mappé à NIST SP 800-207 (Zero Trust Architecture) et ISO 27001 Annexe A.5.15 (Contrôle d'Accès).

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Architecture Zero Trust et conception IAM.
- `03-put in placeation/` : Docker Compose, Terraform et scanner de privilèges Python.
- `04-operations/` : Runbook pour les revues d'accès.
- `05-governance/` : Politique de contrôle d'accès et IAM.

</details>

