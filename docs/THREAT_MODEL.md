# Threat Model — ExpenseGuard (Milestone 1 draft)

This is a **starting skeleton**, not a finished threat model. Filling in the
rest of this document — after you've done your code review and Burp testing —
is your Milestone 1 deliverable. A Staff reviewer will expect you to defend
every row.

## Assets

- Employee PII (name, email, org structure)
- Financial data (expense amounts, categories, reimbursement status)
- Receipt images/PDFs (may contain incidental PII — restaurant names,
  locations, partial card numbers on some receipts)
- Authentication credentials / tokens
- Audit trail integrity

## Actors

- Unauthenticated attacker (internet-facing surface, if this were deployed
  outside a VPN)
- Authenticated employee acting maliciously or with a compromised account
- Authenticated manager acting maliciously or with a compromised account
- Authenticated finance_admin (highest-privilege internal role)
- A compromised or malicious third-party HRIS endpoint

## STRIDE pass — fill this in yourself

For each row, identify: where in the system it applies, whether the current
implementation mitigates it, and if not, what you'd recommend and how you'd
prioritize it.

| Category | Where it could apply in this system | Currently mitigated? | Your finding | Recommendation | Priority |
|---|---|---|---|---|---|
| Spoofing | | | | | |
| Tampering | | | | | |
| Repudiation | | | | | |
| Information Disclosure | | | | | |
| Denial of Service | | | | | |
| Elevation of Privilege | | | | | |

## Data flow diagram

Use `docs/ARCHITECTURE.md` as your starting point and annotate it: mark every
arrow with what crosses it (data type, auth state, format) and note which
arrows cross a trust boundary.

## Questions a Staff reviewer will ask about this document

- Which of your findings would you block a release for, and why?
- Which are you comfortable shipping with a tracked follow-up, and why?
- How would you explain the highest-priority finding to an engineering
  manager who has never heard the word CVSS?
- What's the business impact if the worst finding here were exploited in
  production — not the technical impact, the business one?
