## English
Extend Zero Trust validation to targeted impersonation attempts, token theft, malicious OAuth grants, service-account abuse and privileged-session compromise.

Controls: phishing-resistant MFA for privileged and remote access; separate admin identities; just-in-time privilege; short-lived tokens; conditional access based on device and session risk; OAuth application consent governance; service-account ownership and rotation; session revocation; and periodic access certification.

Test a compromised user and privileged identity. Evidence should show detection, token/session revocation, credential reset, privilege review, recovery of trusted access and investigation of persistence mechanisms. Do not treat successful MFA as proof that a session remains trustworthy.

## Français
Étendre les contrôles Zero Trust aux tentatives d'usurpation ciblées, au vol de jetons, aux consentements OAuth malveillants, aux abus de comptes de service et à la compromission de sessions privilégiées.

Mesures : MFA résistante à l'hameçonnage pour les accès sensibles, comptes administrateurs séparés, privilèges temporaires, jetons de courte durée, accès conditionnel, gouvernance du consentement OAuth, propriétaires identifiés des comptes de service, rotation, révocation des sessions et revue périodique des droits.

Tester la compromission d'un utilisateur et d'un compte privilégié. Les preuves doivent couvrir la détection, la révocation des sessions et jetons, la réinitialisation des secrets, la revue des privilèges et le rétablissement d'un accès de confiance.

## Identity assurance evidence | EN / FR

### English
Evidence should include MFA method and coverage, privileged-role inventory, access review, service-account owner, token lifetime, conditional-access decision, revocation test and recovery validation. Test both human and workload identities. Verify that compromised sessions and refresh tokens are invalidated, not merely that passwords have been changed.

### Français
Les preuves doivent inclure la méthode et la couverture MFA, l'inventaire des rôles privilégiés, la revue des accès, le propriétaire des comptes de service, la durée de vie des jetons, la décision d'accès conditionnel, le test de révocation et la validation de reprise. Tester les identités humaines et techniques. Vérifier l'invalidation des sessions et jetons de renouvellement compromis, pas seulement le changement du mot de passe.
