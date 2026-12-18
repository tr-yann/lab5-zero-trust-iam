[Read in English](iam-policy_en.md) | Version Française

# Politique de gestion des identités et des accès (IAM)

## 1. Objectif
Définir les principes de l'organisation pour l'octroi, la surveillance, la revue et la révocation des accès. Cette politique pédagogique s'inspire des principes du NIST SP 800-207 et des contrôles de l'ISO/IEC 27001:2022, notamment A.5.15. Elle doit être approuvée et adaptée avant toute adoption opérationnelle.

## 2. Moindre privilège et conception des rôles
- Accorder uniquement les accès nécessaires aux responsabilités attribuées à chaque personne.
- Utiliser, lorsque cela est pertinent, des groupes d'accès fondés sur les rôles, avec responsables identifiés et approbations documentées.
- Examiner séparément les accès privilégiés et imposer une authentification et une surveillance renforcées.
- Appliquer la séparation des tâches selon le processus métier et le risque du système ; ne pas supposer que toute combinaison Admin/Helpdesk est intrinsèquement conflictuelle sans règle SoD documentée.

## 3. Revue des accès et cycle de vie
- Définir les processus d'arrivée, de mobilité et de départ avec des responsables métier et système identifiés.
- Revoir les accès selon une périodicité fondée sur les risques et après tout changement de fonction, transfert ou départ.
- Identifier les comptes inactifs à partir d'une source d'activité et d'un seuil explicitement définis. Ne désactiver ou révoquer les accès qu'après vérification du responsable, des exceptions de comptes techniques, des gels juridiques et des dépendances opérationnelles.
- Conserver les décisions de revue, dérogations, approbations et preuves de révocation.

## 4. Périmètre et limites du scanner
Le script Python `privilege_scanner.py` du dépôt est un contrôle de démonstration portant sur les appartenances conflictuelles aux groupes configurés `Admin_Group` et `Helpdesk_Group`. Il n'applique pas cette politique, ne réalise pas une certification générale des accès, ne détecte pas tous les conflits de privilèges et ne désactive pas automatiquement les comptes inactifs. Les constats doivent être examinés et traités par un responsable habilité.

## 5. Dérogations et accès privilégiés
Les accès privilégiés temporaires doivent passer par un processus approuvé et limité dans le temps, avec approbateur nommé, justification, surveillance et révocation vérifiée. Une durée maximale de 24 heures peut être retenue comme objectif interne lorsque cela est adapté ; il ne s'agit ni d'une norme universelle ni d'une capacité implémentée dans ce lab.

## 6. Révision
Réexaminer cette politique au moins une fois par an et après toute évolution importante des identités, de l'activité ou de la réglementation.