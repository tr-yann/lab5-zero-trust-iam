[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Environnement IAM Zero Trust

## Le Problème Métier
L'entreprise s'est historiquement appuyée sur des VPN et des pare-feux. Une fois à l'intérieur du réseau, les utilisateurs disposent de trop de libertés. À la suite d'un audit DORA et NIS2, le Conseil exige une stratégie Zero Trust. L'identité doit devenir le nouveau plan de contrôle.

## Contraintes Réglementaires et de Conformité
- **NIST SP 800-207** : Architecture Zero Trust (ne jamais faire confiance, toujours vérifier, assumer la compromission).
- **ISO 27001 Annexe A.5.15 et A.8.2** : Contrôle d'accès et droits d'accès privilégiés.
- **NIS2 Article 21(2)(a)** : Mesures techniques et organisationnelles pour le contrôle d'accès.
- **DORA Article 9** : Protection et prévention (gestion des identités).

## Critères de Succès
1. **Fournisseur d'Identité :** Une instance Keycloak fonctionnelle tournant localement.
2. **Provisionnement :** Scripts Terraform qui créent des groupes d'utilisateurs spécifiques (ex: `Helpdesk`, `Finance`) et des mappages de rôles.
3. **Moindre Privilège :** Une démonstration claire d'un utilisateur à qui l'on accorde des privilèges excessifs (simulation d'une erreur).
4. **Détection :** Un script Python qui interroge l'API Keycloak, détecte les utilisateurs ayant à la fois des rôles à hauts privilèges (ex: `Admin`) et à faibles privilèges (ex: `Helpdesk`) simultanément, et produit un rapport.

