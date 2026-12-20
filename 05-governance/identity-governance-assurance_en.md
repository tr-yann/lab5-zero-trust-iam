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