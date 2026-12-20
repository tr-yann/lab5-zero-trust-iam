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