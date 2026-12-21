[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 5

## Ce qui a bien fonctionné
- **L'identité comme plan de contrôle :** L'environnement Keycloak local illustre certains contrôles d'identité et d'accès sans nécessiter un lab réseau complexe. Un fournisseur d'identité constitue un composant d'une architecture Zero Trust ; les seuls contrôles d'identité ne suffisent pas à établir une telle architecture.
- **La Gouvernance as Code :** Écrire un script Python pour interroger l'API Keycloak et détecter la dérive des privilèges est une énorme amélioration par rapport aux revues manuelles sur Excel. Cela fournit des preuves immédiates et exploitables pour les auditeurs.

## Ce que je ferais différemment
- **Accès Just-In-Time (JIT) :** Dans un environnement réel, j'intégrerais un workflow pour accorder un accès Admin temporaire uniquement sur demande, plutôt que des privilèges permanents (standing privileges).
- **Alerting :** Le script Python s'affiche actuellement dans la console. En production, il devrait envoyer une alerte à un SIEM (comme Wazuh du Lab 3) ou à un canal Slack.

## Risques Résiduels
- L'exemple Keycloak local utilise HTTP sur l'interface de boucle locale pour le développement ; cette configuration de transport n'est pas acceptable en production. Les déploiements de production exigent HTTPS avec validation des certificats et un point de terminaison ou proxy inverse correctement protégé.
- Le fournisseur Terraform reçoit le secret du client confidentiel et le mot de passe initial de l'utilisateur synthétique via des variables sensibles fournies par l'environnement. Ces valeurs doivent rester hors du contrôle de version et les flux d'état Terraform doivent être protégés ; dans les environnements partagés, utiliser un gestionnaire de secrets ou un mécanisme d'injection contrôlé.

## Note sur les preuves et l'interprétation

Le lab local démontre certains contrôles de gouvernance des identités ; il ne constitue pas un déploiement Zero Trust complet. Les affirmations relatives aux identifiants et à la sécurité des communications doivent correspondre à la configuration Terraform et à l'exécution actuelles. Ne pas qualifier un identifiant de codé en dur sans confirmation dans le code source actuel.
