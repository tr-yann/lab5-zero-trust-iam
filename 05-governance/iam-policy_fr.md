[🇬🇧 Read in English](iam-policy_en.md) | 🇫🇷 Version Française

# Politique de Gestion des Identités et des Accès (IAM)

## 1. Objectif
Définir les règles pour accorder, surveiller et révoquer l'accès aux systèmes de l'entreprise, en alignement avec le NIST SP 800-207 et l'ISO 27001 A.5.15.

## 2. Principe du Moindre Privilège
- Les utilisateurs ne doivent se voir accorder que le niveau d'accès minimum nécessaire pour exercer leurs fonctions.
- L'accès est basé sur les rôles (RBAC). Les utilisateurs sont assignés à des groupes, et non à des permissions individuelles.

## 3. Séparation des Tâches (SoD)
- Un seul utilisateur ne doit pas avoir à la fois un accès administratif (Admin) et un accès opérationnel (Helpdesk) au même système.
- Le script Python `privilege_scanner.py` est le contrôle automatisé qui applique cette politique.

## 4. Revue des Accès
- Les droits d'accès sont examinés chaque trimestre. Tout compte dormant (aucune connexion depuis 90 jours) est désactivé automatiquement.

