[Read in English](iam-architecture_en.md) | Version Française

# Architecture IAM Zero Trust

## 1. Principes fondamentaux
Le NIST SP 800-207 décrit le Zero Trust comme une approche qui supprime la confiance implicite fondée sur l'emplacement réseau. Les décisions d'accès doivent être explicites, tenir compte du contexte et être réévaluées en continu lorsque cela est pertinent. Ce lab se concentre sur le plan d'identité ; il ne met pas en œuvre une architecture Zero Trust d'entreprise complète.

## 2. Conception des composants

### Keycloak (fournisseur d'identité)
- **Rôle :** Fournisseur d'identité central utilisant OpenID Connect (OIDC).
- **Déploiement :** Conteneur Docker local pour l'environnement de formation.
- **Justification :** Simule certaines fonctions d'un fournisseur d'identité d'entreprise sans abonnement cloud. Il ne remplace pas les contrôles de gouvernance des identités ni de résilience d'un environnement de production.

### Terraform (provisionnement des identités)
- **Rôle :** Infrastructure as Code (IaC) pour le provisionnement reproductible de certains objets d'identité et mappages de rôles.
- **Justification :** Une configuration versionnée peut améliorer la reproductibilité, la revue et la traçabilité. Elle ne supprime pas les erreurs de provisionnement : code incorrect, permissions excessives, exposition de l'état Terraform, dérive de configuration et échec de révocation restent des risques. Les changements nécessitent une revue par les pairs, l'inspection du plan, une exécution contrôlée et une réconciliation avec le fournisseur d'identité.

### Python (scanner de gouvernance)
- **Rôle :** Démonstration de contrôles automatisés d'accès via l'API Keycloak.
- **Justification :** Une revue scriptée peut détecter certaines violations de politique entre les campagnes manuelles. Elle complète les contrôles, mais ne remplace ni la certification des accès sous responsabilité métier, ni les processus d'arrivée, de mobilité et de départ, ni la surveillance des accès privilégiés.

## 3. Scénario de menace : accumulation des privilèges
Un utilisateur change de fonction, par exemple du Helpdesk vers la Finance, mais les accès liés à son ancienne fonction ne sont pas révoqués. Cette accumulation de permissions peut contrevenir au moindre privilège et à la séparation des tâches.

Le lab simule ce scénario dans Terraform :
- Créer un groupe **Helpdesk_Group** et un groupe **Admin_Group**.
- Créer un utilisateur de test nommé **john.doe**.
- Affecter intentionnellement l'utilisateur de test aux deux groupes afin de représenter une violation de la politique de provisionnement.
- Exécuter le scanner Python pour détecter cette appartenance inattendue.

Cette appartenance volontairement introduite constitue une donnée de test. Ne pas réutiliser le compte d'exemple ni des affectations contradictoires dans un environnement d'identité de production.
