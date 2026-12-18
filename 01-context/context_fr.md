[Read in English](context_en.md) | Version Française

# Contexte : Environnement IAM Zero Trust

## Problématique métier
Une entité financière réglementée abandonne la confiance implicite fondée sur l'emplacement réseau. Les VPN et les pare-feu restent utiles, mais la simple connexion au réseau de l'entreprise ne doit pas accorder un accès étendu. Le Conseil a mandaté un programme Zero Trust dans lequel l'identité, l'état du terminal, le contexte et le moindre privilège guident les décisions d'accès.

## Contraintes réglementaires et de conformité
- **NIST SP 800-207 :** architecture Zero Trust ; aucune confiance implicite fondée uniquement sur l'emplacement réseau.
- **ISO/IEC 27001:2022, annexe A.5.15 et A.8.2 :** contrôle d'accès et droits d'accès privilégiés.
- **NIS2, article 21, paragraphe 2, point i) :** sécurité des ressources humaines, politiques de contrôle d'accès et gestion des actifs, lorsque NIS2 s'applique.
- **NIS2, article 21, paragraphe 2, point j) :** authentification multifacteur ou authentification continue et communications sécurisées, le cas échéant.
- **DORA, article 9 :** mesures de protection et de prévention, notamment les contrôles d'identité et d'accès, pour les entités financières relevant du champ de DORA.

## Critères de réussite
1. **Fournisseur d'identité :** une instance Keycloak fonctionne localement pour le lab.
2. **Provisionnement :** Terraform crée des groupes d'utilisateurs définis (par exemple `Helpdesk` et `Finance`) ainsi que les correspondances de rôles.
3. **Moindre privilège :** un test contrôlé démontre l'attribution excessive de privilèges comme cas de test intentionnel.
4. **Détection :** un script Python interroge l'API Keycloak, détecte les utilisateurs disposant de rôles incompatibles de privilèges élevés et faibles (par exemple `Admin` et `Helpdesk`) et produit un rapport.

Il s'agit d'un scénario de lab et non d'une détermination du périmètre réglementaire d'une organisation.
