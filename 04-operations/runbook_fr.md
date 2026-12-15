[Read in English](runbook_en.md) | Version Française

# Runbook Opérationnel : Revues d'Accès IAM

## 0. Authentification du scanner et prérequis

Utiliser un client Keycloak confidentiel dédié avec les comptes de service activés. Lui attribuer uniquement les rôles realm-management nécessaires à la consultation des utilisateurs et des groupes (par exemple query-users, view-users et query-groups) ; ne pas lui accorder l'administration complète du realm.

Définir la configuration du scanner dans l'environnement d'exécution :

```bash
export KEYCLOAK_URL="https://keycloak.example.test"
export KEYCLOAK_REALM="security"
export KEYCLOAK_CLIENT_ID="iam-audit"
export KEYCLOAK_CLIENT_SECRET="<secret issu du coffre approuvé>"
```

Le scanner utilise par défaut le flux OAuth2 client-credentials. Maintenir la vérification TLS activée et faire confiance à l'autorité de certification émettrice. Le flux par mot de passe admin-cli est désactivé, sauf activation explicite de KEYCLOAK_ALLOW_PASSWORD_GRANT=true pour un exercice local isolé. Ne pas utiliser cette solution de repli pour les scans planifiés ou en production.

Le scanner vérifie actuellement les appartenances conflictuelles aux groupes Keycloak exacts Admin_Group et Helpdesk_Group. Confirmer ces noms de groupes et les droits de lecture du compte de service avant de planifier le traitement.



## 1. Scan Automatisé
- Exécuter `python privilege_scanner.py` chaque semaine via une tâche cron ou un pipeline CI/CD.
- Tout utilisateur trouvé à la fois dans un groupe privilégié et un groupe standard doit être immédiatement investigué.

## 2. Revue d'Accès Manuelle (Trimestrielle)
- Exporter la liste de tous les utilisateurs et de leurs groupes assignés depuis Keycloak.
- Envoyer la liste aux responsables de départements pour approbation.
- Révoquer tout accès qui n'est plus nécessaire (moindre privilège).

## 3. Processus d'Escalade de Privilèges
- Si un utilisateur a besoin d'un accès Admin temporaire, il doit en faire la demande via un ticket.
- L'accès est accordé via un rôle "Just-In-Time" (JIT) avec une durée maximale de 24 heures.
- Le scanner automatisé s'exécute quotidiennement pour s'assurer que les rôles JIT ne restent pas actifs.


