[🇬🇧 Read in English](iam-architecture_en.md) | 🇫🇷 Version Française

# Architecture IAM Zero Trust

## 1. La Philosophie de Base
Selon le modèle Zero Trust du NIST SP 800-207, nous devons "ne jamais faire confiance, toujours vérifier" et "assumer la compromission". Dans ce lab, nous nous concentrons sur le plan d'identité : l'emplacement réseau n'accorde plus l'accès. L'identité, le contexte et le moindre privilège sont le nouveau périmètre.

## 2. Conception des Composants

### Keycloak (Fournisseur d'Identité)
- **Rôle :** Fournisseur d'Identité centralisé (IdP) utilisant OpenID Connect (OIDC).
- **Déploiement :** Conteneur Docker local.
- **Justification :** Simule un IdP d'entreprise (comme Entra ID ou Okta) sans coûts cloud.

### Terraform (Provisionnement)
- **Rôle :** Infrastructure as Code (IaC) pour l'identité.
- **Justification :** Crée des utilisateurs, des groupes et des mappages de rôles de manière déterministe. Dans un véritable environnement Zero Trust, l'erreur humaine lors du provisionnement des accès est le plus grand risque. L'IaC empêche les erreurs manuelles et fournit une piste d'audit.

### Python (Scanner de Gouvernance)
- **Rôle :** Vérification automatisée de la conformité.
- **Justification :** Les revues d'accès sont souvent manuelles et peu fréquentes. Un script automatisé agit comme un outil de Contrôle Continu (CCM), interrogeant l'API Keycloak pour détecter la "dérive des privilèges".

## 3. Le Modèle de Menace (Dérive des Privilèges)
La menace d'identité la plus courante est la "dérive des privilèges". Un utilisateur rejoint l'entreprise en tant que technicien Helpdesk, puis passe à la Finance, mais ses anciens rôles Helpdesk ne sont jamais révoqués.

Nous allons simuler ce scénario exact dans Terraform :
- Nous allons créer un `Helpdesk_Group` et un `Admin_Group`.
- Nous allons créer un utilisateur nommé `john.doe`.
- Nous allons intentionnellement assigner `john.doe` aux DEUX groupes, simulant une erreur de provisionnement.
- Le scanner Python aura pour tâche de trouver cette violation exacte.

