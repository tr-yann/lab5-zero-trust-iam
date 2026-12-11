[🇬🇧 Read in English](runbook_en.md) | 🇫🇷 Version Française

# Runbook Opérationnel : Revues d'Accès IAM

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

