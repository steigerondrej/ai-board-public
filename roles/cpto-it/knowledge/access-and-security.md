# Access and Security
Verified: 2026-12-17 · Valid for: 6 months (until 2027-06-17), legal part 12 months or until amendment · Sources: [1]–[17]
Context: Small company of up to 50 people without its own IT: cloud email and SaaS tools, people in the field on mobile phones, external IT service. Written for a non-expert: what to set up and in what order. Does not apply to regulated providers under Act 264/2025 Coll. (they have NÚKIB decrees) or to the legal side of a personal data breach (`cfo-legal`, `roles/cfo-legal/knowledge/gdpr-controller.md`).

## Rules and procedures
### Multi-factor authentication (MFA)
- MFA on all accounts that offer it; start with the most sensitive: bank, accounting and taxes, payment accounts, Google/Microsoft/Apple account, email, password manager, website [1].
- Sign-in to cloud services should always use MFA; always on admin accounts and accounts reachable from the internet too [2].
- From strongest: phishing-resistant (FIDO/WebAuthn, security key) > code from an app or push with number entry > push without a number > SMS and voice call, those only as a last resort [3].
- A small company that does not yet have phishing-resistant MFA should use a code from an app or push with number entry. Phishing-resistant MFA first for admins and people with broad privileges [3].
- Passwords, SMS, one-time codes and push are not phishing-resistant; only cryptographic authentication bound to the service is, e.g. WebAuthn/FIDO2 [4].
- Turn on passkeys for key accounts where possible; elsewhere a strong password and 2SV. Any 2SV is better than none [5].
### Passwords and password manager
- A password as the only factor at least 15 characters, a password within MFA at least 8; allow a length of at least 64 characters [4].
- No composition rules (uppercase, lowercase, digits, symbols) and no mandatory periodic change; change it mandatorily when there is evidence the password leaked [4].
- A new password is compared against a list of common, expected and leaked passwords [4]. Allow a password manager, autofill and pasting [4].
- Cyber Essentials: without MFA at least 12 characters, or 8 characters with blocking of common passwords; do not enforce expiration or complexity; give people a password manager; have a procedure for a quick change when compromise is suspected [2]. Do not use the password anywhere else and do not share it with colleagues [6].
### Shared accounts
- Everyone signs in with their own unique credentials [2]; unique passwords on everything [7].
- Why not a shared account: you can't tell who did what, and when one person leaves, the password has to be changed for everyone [product]. Where the tool forces a shared account (a tablet on a shift), the password only in the shared vault of the password manager and a change every time someone leaves [product].
### Onboarding and offboarding
- A documented procedure for granting access at onboarding or a role change and for removing it: block accounts immediately after termination, removal of rights or a role change [7]. Remove unneeded accounts, including suppliers' ones; review who has access to what after a few months [2][5].
- Product rule: access is removed the same day the person leaves, according to the list of systems from the inventory (`tools-and-costs.md`) [product].
- Microsoft 365: first a password reset and "sign out of all sessions" (effective within an hour); blocking sign-in alone can take up to 24 h. After the license is removed or the account is deleted, the mailbox is kept for 30 days, then deleted [8] [product].
- Google Workspace: a deleted user can be restored only for 20 days, after that the data is gone [9] [product]. So first block and hand over the data, delete only afterwards [8][9].
- Example: a field worker leaves on Friday at 14:00 and has access to 5 systems. At 5 minutes per system that is 25 minutes of work the same day [product]. The mailbox and drive are handed to the manager within 30 days, otherwise they disappear [8]; if it were a Google account deleted at 14:00, photos of handover protocols are irreversibly gone after 20 days [9].
### Least privilege and admin accounts
- Sensitive information only for those who need it for their work [1]. Remove special rights when they are no longer needed [2].
- Admin rights only on a separate admin account, email and web from a regular account [2][7]. Someone with admin rights who opens a malicious attachment gives them to the ransomware too, which then encrypts much more data [2].
- MFA on all admin accounts, including those managed by a supplier [7].
### Supplier access (service technician)
- Accounts of suppliers and support are part of the company's account review [2]; supplier admin access with MFA [7]; remove it after the work or contract ends [5].
- A supplier with access to sensitive data or systems should have security requirements in the contract [6] (the contract is handled by `cfo-legal`, sourcing by `coo-suppliers`).
- Product rule: the technician gets their own or a temporary account, never the managing director's (jednatel) password; after the intervention the access is closed and what they changed is recorded [product].
### 3-2-1 backups and a restore test
- 3 copies of important data, on 2 different types of storage, 1 off site; back up automatically and regularly; test full and partial restore and be able to go back at least 7 days [10].
- Back up everything the company needs to operate (emails, invoicing, documents, customer data); disconnect the external drive after the backup; protect online backups with 2SV; test the restore before it is needed [5].
- At least one isolated copy and backups protected the same as the original [7]. A regular restore test is in CIS only from IG2 (quarterly) [7], but ENISA and CISA recommend it to everyone [6][10]. Before restoring, verify that the backup is not damaged or compromised [1].
### SaaS data backups (shared responsibility)
- With SaaS, the data, settings, identities and users always remain the customer's responsibility; the vendor is responsible for the infrastructure [11] [product].
- The recovery window for deleted data in the cloud (30 days Microsoft 365, 20 days for a deleted Google Workspace user) is not a backup [8][9] [product].
- Product rule: for email, drive and key SaaS (shifts, invoicing), find out how the data can be exported and keep a copy outside that tool [product].
### Phishing and fraudulent payments
- Signs: a strange address, an unexpected attachment, a generic greeting, unknown links, mistakes. When in doubt, get in touch through the contact from the official website, not from the email [5].
- Verify a change of bank account through another channel; when money has gone out, call the bank right away and ask for the payment to be recalled [12].
- Product rule: a payment to a new or changed account is approved by two people and verified by phone at a number the company already has [12] [product].
- Warning signs: emails you didn't write, unknown sign-ins, unauthorized payments; report suspicious messages without blaming anyone [5].
### When a breach is suspected (technically)
- Contact the account provider; check forwarding rules and filters in the mailbox; change the password of the compromised account and of all with the same password; sign out of all devices; turn on 2SV; update devices; warn contacts; go through bank transactions [13].
- Limit the spread, find out the scope, cause and severity, agree with whoever is helping; after the incident write down what happened and what is changing [1].
- A company outside regulation can report an incident to NÚKIB voluntarily through the NÚKIB Portal [14].
- If personal data is involved, the assessment and the report to ÚOOÚ (data protection authority) within 72 hours are handled by `cfo-legal`; IT supplies the facts: what, when, how many records, what is stopped [product].
### Act 264/2025 Coll. (NIS2) and a small cleaning company
- Effective as of 1 Nov 2025. The regulated service must be on the list in the decree and the provider must be a medium or large enterprise under Recommendation 2003/361/EC, or otherwise significant; report to NÚKIB within 60 days [14].
- Small enterprise: fewer than 50 employees and turnover or balance sheet total up to 10M EUR; within a group, the group's figures may be counted. How DPP (agreements to complete a job) and DPČ (agreements to perform work) count toward the headcount 🟡 from general knowledge, unverified.
- The list of services in Decree 408/2025 Coll. (effective 1 Nov 2025) does not include cleaning, facility management or services for households; it regulates small enterprises only for selected services (e.g. telecommunications, trust services) [16].
- Special cases under § 5 (the only provider in the Czech Republic, impact on more than 125,000 people, critical infrastructure) an ordinary cleaning company does not meet [14].
- **Conclusion:** a small cleaning company of up to 50 people and 10M EUR is not directly subject to the act and reports nothing to NÚKIB [14][15][16]. Reassess when it outgrows one of the thresholds, becomes part of a larger group, or starts providing a service from the list (e.g. waste management) [15][16].
- Indirectly: a regulated customer must put security requirements into contracts with suppliers (audit, incidents, exit) [17]. Whether this obligation extends to a cleaning company with access to the customer's buildings depends on the customer 🟡 from general knowledge, unverified.

## How Systems and IT uses this
- It assesses the state in this order: MFA on email, bank and admins, people leaving, backups and restore test, admin accounts, suppliers, passwords [1][2][3].
- It recommends cheap measures with a big effect before purchases; it sets nothing up itself, it writes who does it and by when.
- For NIS2 it goes by size and the list of services, not by impression; when size changes it proposes a new assessment [14][15][16].
- It handles a breach technically, hands the legal reporting to `cfo-legal`.

## Common mistakes
- Enforcing periodic password change and complexity instead of length and checking against leaked passwords [4][2].
- Treating SMS as sufficient MFA for admins [3].
- Deleting the account of a person who left right away, without handing over the data; or conversely letting the account keep running [8][9][7].
- Relying on the cloud vendor to back up the data for the company [11].
- Backing up and never trying a restore [5][10].
- Sharing one admin account with the IT technician [2][7].
- Paying to a supplier's "new account" based on an email alone [12].
- Claiming that NIS2 applies to every company, or that it applies to no one under 50 people without checking the list of services [14][16].

## Sources
[1] NIST, NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, NIST SP 1300, 2024-02, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf, accessed 2026-12-17
[2] NCSC, Cyber Essentials: Requirements for IT Infrastructure v3.3, 2026-04 (User access control), https://www.ncsc.gov.uk/files/cyber-essentials-requirements-for-it-infrastructure-v3-3.pdf, accessed 2026-12-17
[3] CISA, Implementing Phishing-Resistant MFA (fact sheet), 2022-10, https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf, accessed 2026-12-17
[4] NIST, SP 800-63B-4 Digital Identity Guidelines: Authentication and Authenticator Management, 2025-08 (3.1.1.2 Password Verifiers, phishing resistance), https://pages.nist.gov/800-63-4/sp800-63b.html, accessed 2026-12-17
[5] NCSC, Small organisations guide to cyber security (Secure your important online accounts; Backing up your data; Spotting cyber attacks), publikováno 2026-04-09, revize 2026-07-21, https://www.ncsc.gov.uk/collection/small-organisations-guide-to-cyber-security, accessed 2026-12-17
[6] ENISA, Kybernetická bezpečnost pro malé a střední podniky: 12 kroků k zabezpečení vašeho podniku, 2021-06-28, https://www.enisa.europa.eu/sites/default/files/all_files/ENISA%20Cybersecurity%20guide%20for%20SMEs_CS.pdf, accessed 2026-12-17
[7] Center for Internet Security, CIS Controls Assessment Specification, Controls 5, 6 a 11 (safeguardy 5.2, 5.4, 6.1, 6.2, 6.5, 11.1–11.5; verze na stránce neuvedena, číslování odpovídá v8/v8.1), https://cas.docs.cisecurity.org/en/latest/source/Controls6/, accessed 2026-12-17
[8] Microsoft Learn, Remove a former employee: Overview a Step 1, aktualizováno 2026-12-15, https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee, accessed 2026-12-17 [product]
[9] Google Workspace Help, Restore a recently deleted user, https://knowledge.workspace.google.com/admin/users/restore-a-recently-deleted-user, accessed 2026-12-17 [product]
[10] CISA, Back Up Business Data, https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data, accessed 2026-12-17
[11] Microsoft Learn, Shared responsibility in the cloud, aktualizováno 2026-12-16, https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility, accessed 2026-12-17 [product]
[12] FBI IC3, Business Email Compromise: The $50 Billion Scam, I-060923-PSA, 2023-06-09, https://www.ic3.gov/PSA/2023/psa230609, accessed 2026-12-17
[13] NCSC, Recovering a hacked account, publikováno 2018-12-17, revize 2022-08-24, https://www.ncsc.gov.uk/guidance/recovering-a-hacked-account, accessed 2026-12-17
[14] Zákon č. 264/2025 Sb., o kybernetické bezpečnosti (§ 3–6, § 15 odst. 5), účinnost 1. 11. 2025, https://www.zakonyprolidi.cz/cs/2025-264, accessed 2026-12-17
[15] Evropská komise, SME definition (doporučení 2003/361/ES), https://single-market-economy.ec.europa.eu/smes/sme-fundamentals/sme-definition_en, accessed 2026-12-17
[16] NÚKIB, Vyhláška č. 408/2025 Sb., o regulovaných službách (příloha), účinnost 1. 11. 2025, https://www.zakonyprolidi.cz/cs/2025-408, accessed 2026-12-17
[17] NÚKIB, Vyhláška č. 410/2025 Sb., o bezpečnostních opatřeních poskytovatele regulované služby v režimu nižších povinností (§ 3 odst. 5, příloha č. 2), https://www.zakonyprolidi.cz/cs/2025-410, accessed 2026-12-17
