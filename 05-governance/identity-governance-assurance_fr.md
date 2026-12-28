# Gouvernance des identités et assurance des accès

Dossier illustratif de gouvernance IAM pour l'environnement synthétique du laboratoire.

## Responsabilités
Les responsables métier approuvent le besoin d'accès et portent le risque métier. Les propriétaires applicatifs et des données définissent les conditions. L'IT attribue et retire les droits. Le RSSI définit les exigences de sécurité et suit les expositions. L'audit interne apporte une assurance indépendante et n'exploite pas les contrôles qu'il audite.

## Contrôles du cycle de vie
| Événement | Contrôle | Preuve |
| --- | --- | --- |
| Arrivée | Rôle approuvé, vérification d'identité et accès initial | Demande et approbation |
| Mobilité | Réévaluation des droits hérités et incompatibilités | Dossier de changement et recertification |
| Départ | Révocation rapide des comptes et accès distants | Flux de départ et preuve de révocation |
| Accès privilégié | Identité admin distincte, approbation, journalisation et revue | Enregistrement PAM et revue |
| Urgence | Accès exceptionnel contrôlé et revue a posteriori | Journal d'accès d'urgence |

## Indicateurs de gestion
Comptes orphelins, comptes privilégiés sans propriétaire, revues en retard, délai de révocation, conflits de séparation des tâches et usage des accès d'urgence.

## Liste d'assurance
- [ ] Accès reliés à un rôle et à un besoin métier.
- [ ] Identités privilégiées gouvernées séparément.
- [ ] Mobilités et départs déclenchent des changements rapides.
- [ ] Revues documentées et exceptions suivies.
- [ ] Incompatibilités de fonctions évaluées.
- [ ] Accès d'urgence surveillés et revus.

## Cycle de vie cryptographique des identités et des racines de confiance

Inclure les services d’identité et d’authentification dans l’inventaire cryptographique : clés de signature du fournisseur d’identité, clés de signature et de chiffrement SAML/OIDC, certificats de signature des jetons, relations de fédération, autorités de certification, dépendances HSM, points de terminaison TLS et identifiants interservices. Consigner le propriétaire des clés/certificats, les algorithmes et paramètres, les échéances et fenêtres de rotation, les applications dépendantes, les dépendances fournisseurs, les voies de mise à niveau et les modalités de reprise. Prioriser les ancres de confiance et les services d’identité, dont dépendent de nombreuses applications. Tester le renouvellement des clés, l’actualisation des métadonnées, la validation des jetons, la continuité des sessions et le retour arrière avec des applications représentatives avant toute modification en production. Exiger des fournisseurs des preuves de support des protocoles hybrides et post-quantiques ainsi que de crypto-agilité ; distinguer le renforcement transitoire des clés conventionnelles de la migration post-quantique effective.


## Assurance du transport et de la pagination du scanner

Le scanner refuse les points de terminaison HTTP non locaux et exige HTTPS pour les hôtes Keycloak distants. Les URL contenant des identifiants intégrés, une chaîne de requête ou un fragment sont rejetées avant l'authentification. HTTP reste autorisé uniquement pour le développement local sur une adresse de bouclage.

La pagination échoue de manière fermée en cas de page mal formée, de répétition d'une page complète, d'identifiants de ressources dupliqués ou de dépassement du nombre maximal de pages. Ces contrôles évitent qu'un point de terminaison défaillant produise silencieusement une revue des privilèges incomplète ou dupliquée.

Ces contrôles ne prouvent pas que le compte de service configuré dispose de toutes les permissions de lecture nécessaires dans Keycloak. Les permissions sur le realm, les utilisateurs, les groupes et les appartenances doivent être validées sur la version Keycloak cible dans un environnement contrôlé. Le scan signale actuellement l'appartenance directe aux deux groupes configurés ; il ne constitue pas une analyse complète des permissions effectives ni de la composition des rôles.
