# Lab 5: Zero Trust Identity and Access Management (IAM)

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A mid-sized financial entity needs to migrate from a flat network perimeter to a Zero Trust architecture. The primary challenge is managing identity and access. The CISO requires a lab environment that demonstrates how to provision roles via Infrastructure as Code, enforce least privilege, and automatically detect "privilege creep" (users or systems accumulating too many permissions over time).

## Key Features
- **Identity Provider:** A local Keycloak instance deployed via Docker.
- **Infrastructure as Code:** Terraform configuration to provision users, groups, and roles.
- **Automated Governance:** A Python scanner that uses a least-privilege Keycloak service account through the client-credentials grant and detects conflicting group memberships. The admin-cli password grant is disabled unless explicitly enabled for a local demonstration.
- **Framework Alignment:** Mapped to NIST SP 800-207 (Zero Trust Architecture) and ISO 27001 Annex A.5.15 (Access Control).

## Run the local Keycloak instance

The development server is published on loopback only. Supply a unique local administrator password; the Compose file has no built-in default credentials.

```bash
export KEYCLOAK_ADMIN=lab-admin
export KEYCLOAK_ADMIN_PASSWORD="$(python -c 'import secrets; print(secrets.token_urlsafe(24))')"
docker compose -f 03-implementation/docker-compose.yml up -d
curl --fail http://127.0.0.1:8080/realms/master
docker compose -f 03-implementation/docker-compose.yml down
```

This `start-dev` configuration is for an isolated training environment, not production. Do not expose port 8080 beyond the local host.

## Secure Terraform authentication

Use a dedicated confidential Keycloak client with only the realm-management permissions required to create and manage the lab groups and synthetic user. Do not use the built-in `admin-cli` password grant or commit secrets.

```bash
export TF_VAR_keycloak_client_secret='<dedicated service-account client secret>'
export TF_VAR_initial_user_password='<unique password of at least 16 characters>'
terraform -chdir=03-implementation init
terraform -chdir=03-implementation validate
terraform -chdir=03-implementation plan
```

The initial password is marked temporary so the synthetic user must change it at first sign-in. Supply both sensitive values through the shell or a secrets manager, never through a committed `.tfvars` file.

## Exécuter l'instance Keycloak locale

Le serveur de développement est publié uniquement sur l'interface locale. Fournir un mot de passe administrateur local unique ; le fichier Compose ne contient aucun identifiant par défaut.

```bash
export KEYCLOAK_ADMIN=lab-admin
export KEYCLOAK_ADMIN_PASSWORD="$(python -c 'import secrets; print(secrets.token_urlsafe(24))')"
docker compose -f 03-implementation/docker-compose.yml up -d
curl --fail http://127.0.0.1:8080/realms/master
docker compose -f 03-implementation/docker-compose.yml down
```

Cette configuration `start-dev` est réservée à un environnement pédagogique isolé, et non à la production. Ne pas exposer le port 8080 au-delà de l'hôte local.

## Authentification Terraform sécurisée

Utiliser un client Keycloak confidentiel dédié, doté uniquement des autorisations realm-management nécessaires à la création et à la gestion des groupes du laboratoire et de l'utilisateur synthétique. Ne pas utiliser le flux par mot de passe du client intégré `admin-cli` et ne jamais versionner de secrets.

```bash
export TF_VAR_keycloak_client_secret='<secret du compte de service dédié>'
export TF_VAR_initial_user_password='<mot de passe unique de 16 caractères minimum>'
terraform -chdir=03-implementation init
terraform -chdir=03-implementation validate
terraform -chdir=03-implementation plan
```

Le mot de passe initial est temporaire afin que l'utilisateur synthétique doive le modifier lors de sa première connexion. Fournir ces deux valeurs sensibles via le shell ou un gestionnaire de secrets, jamais dans un fichier `.tfvars` versionné.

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

<a id="french-version"></a>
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

- [Phishing-tool threat model and defensive validation (EN/FR)](https://github.com/tr-yann/lab3-detection-response-reporting/blob/main/docs/PHISHING_TOOL_DEFENSIVE_VALIDATION.en-fr.md)

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)

## Governance and leadership resources

- [Identity governance and access assurance (EN)](05-governance/identity-governance-assurance.en.md)
- [Identity governance and access assurance (FR)](05-governance/identity-governance-assurance.fr.md)


## Scenario status / Statut du scénario

This is a synthetic local IAM exercise. The identity provider, users, groups and access events are lab fixtures; they do not represent a production tenant or a real organisation's access-control posture.

Il s’agit d’un exercice IAM local et synthétique. Le fournisseur d’identité, les utilisateurs, les groupes et les événements d’accès sont des éléments de laboratoire ; ils ne représentent ni un tenant de production ni la posture de contrôle d’accès d’une organisation réelle.
