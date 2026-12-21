[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 5

## What Worked Well
- **Identity as a control plane:** The local Keycloak setup illustrates selected identity and access controls without requiring a complex network lab. An identity provider is one component of a Zero Trust architecture; identity controls alone do not establish Zero Trust.
- **Governance as Code:** Writing a Python script to query the Keycloak API and detect privilege creep is a huge step up from manual Excel reviews. It provides immediate, actionable evidence for auditors.

## What I Would Do Differently
- **Just-In-Time (JIT) Access:** In a real environment, I would integrate a workflow (like Keycloak's built-in features or a third-party tool) to grant temporary Admin access only when requested, rather than standing privileges.
- **Alerting:** The Python script currently prints to the console. In production, it should send an alert to a SIEM (like Wazuh from Lab 3) or a Slack channel.

## Residual Risks
- The local Keycloak example uses HTTP on loopback for development; this is not an acceptable production transport configuration. Production deployments require HTTPS with certificate validation and an appropriately protected reverse-proxy or service endpoint.
- The Terraform provider receives its confidential-client secret and the synthetic user's initial password through sensitive variables supplied from the environment. Keep these values out of source control and state-accessible workflows; protect the Terraform state and use a secrets manager or equivalent controlled injection in shared environments.

## Evidence and interpretation note

The local lab demonstrates selected identity-governance checks; it is not a complete Zero Trust deployment. Credential handling and transport-security statements must match the current Terraform and runtime configuration. Do not describe a credential as hard-coded unless the current source confirms it.
