[Lire en Français](iam-policy_fr.md) | English Version

# Identity and Access Management (IAM) Policy

## 1. Purpose
Define the organisation's principles for granting, monitoring, reviewing and revoking access. This training policy is aligned conceptually with NIST SP 800-207 and ISO/IEC 27001:2022 controls, including A.5.15. It must be approved and tailored before operational adoption.

## 2. Least privilege and role design
- Grant only the access necessary for an individual's assigned responsibilities.
- Use role-based access groups where appropriate, with named owners and documented approval.
- Review privileged access separately and require stronger authentication and monitoring.
- Apply segregation of duties according to business process and system risk; do not assume that every Admin/Helpdesk combination is inherently conflicting without a documented SoD rule.

## 3. Access review and lifecycle
- Define joiner, mover and leaver workflows with accountable business and system owners.
- Review access at a risk-based cadence and after role changes, transfers or termination.
- Identify dormant accounts using an explicitly defined activity source and threshold. Disable or revoke access only after ownership, service-account exceptions, legal holds and operational dependencies have been checked.
- Retain review decisions, exceptions, approvals and revocation evidence.

## 4. Scanner scope and limitations
The repository's Python `privilege_scanner.py` is a demonstration check for membership conflicts between the configured `Admin_Group` and `Helpdesk_Group` groups. It does not enforce this policy, perform general access certification, detect all privilege conflicts, or automatically disable dormant accounts. Findings require review and action by an authorised owner.

## 5. Exceptions and privileged access
Temporary privileged access should use an approved, time-limited workflow with a named approver, justification, monitoring and verified revocation. A 24-hour maximum may be adopted as an internal target where suitable; it is not a universal standard or an implemented capability of this lab.

## 6. Review
Review this policy at least annually and after material identity, business or regulatory changes.