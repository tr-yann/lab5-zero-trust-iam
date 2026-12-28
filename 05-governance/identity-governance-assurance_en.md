# Identity Governance and Access Assurance

Illustrative IAM governance pack for the synthetic environment in this lab.

## Accountability
Business owners approve access need and own business risk. Application and data owners define access conditions. IT provisions and removes access. The CISO sets security requirements and monitors material exposure. Internal audit provides independent assurance and should not operate the controls it audits.

## Lifecycle controls
| Event | Control | Evidence |
| --- | --- | --- |
| Joiner | Approved role, identity proofing and initial access | Request and approval |
| Mover | Reassess inherited permissions and conflicting duties | Change and recertification record |
| Leaver | Timely revocation across accounts and remote access | Termination feed and revocation evidence |
| Privileged access | Separate admin identity, approval, logging and review | PAM record and review |
| Emergency access | Controlled break-glass and retrospective review | Emergency access log |

## Management indicators
Orphan accounts, privileged accounts without owners, overdue access reviews, revocation time, segregation-of-duties conflicts and emergency access usage.

## Assurance checklist
- [ ] Access linked to role and business need.
- [ ] Privileged identities separately governed.
- [ ] Movers and leavers trigger timely changes.
- [ ] Reviews evidenced and exceptions tracked.
- [ ] Conflicting duties assessed.
- [ ] Emergency access monitored and reviewed.

## Cryptographic identity and trust-root lifecycle

Include identity and authentication services in the cryptographic inventory: identity-provider signing keys, SAML/OIDC signing and encryption keys, token-signing certificates, federation trust, certificate authorities, HSM dependencies, TLS endpoints and service-to-service credentials. Record key/certificate ownership, algorithm and parameters, expiry and rotation windows, relying applications, supplier dependencies, upgrade path and recovery arrangements. Prioritise trust anchors and identity services because many applications depend on them. Test key rollover, metadata refresh, token validation, session continuity and rollback with representative relying parties before production changes. Obtain supplier evidence for post-quantum and hybrid protocol support and crypto-agility; distinguish interim conventional-key hardening from actual post-quantum migration.


## Scanner transport and pagination assurance

The scanner rejects non-loopback HTTP endpoints and requires HTTPS for remote Keycloak hosts. URLs containing embedded credentials, query strings or fragments are rejected before authentication. Local HTTP remains available only for loopback development.

Pagination fails closed on malformed pages, repeated full pages, duplicate resource identifiers and an excessive page count. This prevents a broken or misbehaving endpoint from silently producing a truncated or duplicated privilege review.

These controls do not establish that the configured service account has complete Keycloak administrative read permissions. Validate required realm, user, group and membership permissions against the target Keycloak version in a controlled environment. The scan currently reports direct membership in the two configured groups; it is not a full effective-permission or role-composition analysis.
