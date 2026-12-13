# CSSP Revision Notes: Cybersecurity and Secure Programming

*Plain-language revision notes for the written final assessment. They focus on the 20% of the material that answers most questions.*

> **About these notes.** A summary of the module's lecture notes (CSSP Lecture Notes to date), [slides](CSSP%20Complete%20Lecture%20Slides.pdf) and labs. Real organisations (HSE, Adobe, First American, Target, Cloudflare and others) are incidents discussed in lectures. Cedar Home, Riverton Live, Tallow Hill Coffee and the people named in examples are fictional lab scenarios.

**Final assessment:** written, 2 hours, 25% of the module.

**Priority:** ★★★ know it well enough to explain it · ★★ know the main idea · ★ background

---

## Contents

**Start here:** [The 80/20 core](#the-8020-core) · [How to write a strong answer](#how-to-write-a-strong-answer) · [Key terms](#key-terms-used-throughout)

**Topics**
1. [Cybersecurity foundations](#1-cybersecurity-foundations)
2. [Threat modelling](#2-threat-modelling)
3. [Data hiding](#3-data-hiding)
4. [OWASP Top 10 (2025)](#4-owasp-top-10-2025)
5. [Security signals and evidence](#5-security-signals-and-evidence)
6. [NTFS security analysis](#6-ntfs-security-analysis)
7. [Information disclosure and safe failure](#7-information-disclosure-and-safe-failure)
8. [Malware and ransomware](#8-malware-and-ransomware)
9. [Authentication and password storage](#9-authentication-and-password-storage)
10. [Sessions, cookies and access control](#10-sessions-cookies-and-access-control)
11. [SQL injection](#11-sql-injection)
12. [OS command injection](#12-os-command-injection)
13. [Ethical hacking and the penetration test](#13-ethical-hacking-and-the-penetration-test)
14. [Malware artefacts and indicators of compromise](#14-malware-artefacts-and-indicators-of-compromise)
15. [Writing YARA rules](#15-writing-yara-rules)
16. [Automating security tasks](#16-automating-security-tasks)

**Practise:** [Scenario practice for the written exam](notes/written-practice.md)

**More detail (separate pages):** [Last-minute summary](notes/last-minute-summary.md) · [Final review sheet](notes/13-final-review-sheet.md) · [Lab walkthroughs](notes/11-lab-walkthroughs.md) · [Calculations](notes/12-calculations.md) · [SQL injection in depth](notes/appendix-a-sql-injection.md) · [OS command injection in depth](notes/appendix-b-os-command-injection.md) · [Week 4 and Week 7 labs](notes/appendix-c-week-4-and-week-7-labs.md)

---

## The 80/20 core

Eight ideas sit behind most of the module. If an answer uses the right one, it is usually on track.

| # | Idea | In one line |
|---|---|---|
| 1 | **A clue is not proof** | A record shows *what* happened on a system, not *who* did it or *why*. Say "warrants investigation" and name an independent check |
| 2 | **The server decides** | The user controls the browser. Only server-side checks are enforced |
| 3 | **Hiding is not fixing** | A hidden button, field or error, or a deleted key, still leaves the data or capability in place |
| 4 | **Keep data apart from instructions** | Bind SQL parameters; pass an argument list with no shell; encode output for its destination |
| 5 | **Layers, because controls fail** | Prevent → Detect and respond → Recover. Detection without an owner protects nobody |
| 6 | **Fail closed** | If permission can't be checked, refuse. Tell outsiders little; keep detail in protected logs |
| 7 | **Contain and revoke first** | A leaked key or a compromise: cut access and kill credentials before cleaning up |
| 8 | **Every tool and rule has limits** | Say what it found, what it can't see, and how you tested it (false positives and misses) |

*Idea 2 in the Week 4 lab:* a browser limit such as `max="2"` is bypassed with developer tools, `curl` or a proxy. The server must validate with an allowlist and calculate prices and totals itself.

### Idea 1 in practice: what evidence shows, and what it can't

| Evidence | Shows | Does NOT show |
|---|---|---|
| 4625 failures then 4624 success | Logon attempts and a success for an account | Who was at the keyboard |
| Source IP address | Where the connection came from | A person's identity |
| New Run key | A program set to start at sign-in | That it is malware, or when it was added |
| USBSTOR entry | A USB storage device was connected | That any file was copied |
| SHA-256 mismatch | The bytes changed | Who changed them, when or why |
| SI/FN timestamp mismatch | An inconsistency | Tampering (copy or restore also explain it) |
| USN rename record | A file object was renamed | Which person or process did it |
| Valid digital signature | Who signed it; unchanged since | That it is harmless |
| Ransom note | The attacker's claims | What was really encrypted or stolen |
| YARA match / IoC hit | A pattern is present | Compromise, without corroboration |

### Idea 4 in practice: keep data apart from instructions

```text
Interpreter   UNSAFE: data joined into code          SAFE: data passed separately
───────────   ─────────────────────────────────      ─────────────────────────────────
Database      "... LIKE '%" + term + "%'"            "... LIKE ?"  + bound value
Shell         "ping " + host   (shell=True)          ["ping", "--", host]  (no shell)
Browser       page HTML += comment                   output encoding for the context
```

---

## How to write a strong answer

Use the same five steps for almost any question. 🧠 **"What, Why, Example, Limit, Fix."**

| Step | What to write |
|---|---|
| **What** | Define the term in one sentence |
| **Why** | Why it matters: which CIA goal or which harm |
| **Example** | A lecture case or lab scenario (HSE, Adobe, First American, Lina and Omar) |
| **Limit** | What it does *not* show or prevent |
| **Fix** | The control, placed where it is enforced (usually the server) |

**For evidence or scenario questions:** what the record **shows** → what it **can't show** → what you would **check next**.

**For "compare" questions:** one line each, then the deciding difference (e.g. authentication = who you are; authorisation = what you may do).

**Precise wording earns marks.** Prefer "reduces", "suggests", "consistent with" to "proves", "always", "eliminates".

---

## Key terms used throughout

| Term | Meaning |
|---|---|
| **Least privilege** | Give each user, account or process only the access its task needs |
| **Persistence** | A way for an attacker or program to survive a reboot (e.g. Run keys, scheduled tasks) |
| **XSS** (cross-site scripting) | Attacker script injected into a page that other users load |
| **CSRF** (cross-site request forgery) | Another site makes your browser send an unwanted, authenticated request |
| **IDOR / BOLA** | Insecure Direct Object Reference / Broken Object Level Authorization: reading another user's record by changing its ID |
| **BOPLA** | Broken Object Property Level Authorization: reading or changing a field you shouldn't |
| **WAF** | Web application firewall: filters HTTP traffic; an extra layer, not a fix for code |
| **ORM** | Object-relational mapper: a library that builds SQL from code objects |
| **CWE / CVE** | Catalogue of weakness *types* / identifier for one specific known flaw |
| **MITRE ATT&CK** | Public catalogue of attacker techniques (e.g. T1547.001 = Run keys) |
| **Telemetry** | Security data collected from systems: logs, process, network and endpoint events |
| **Static / dynamic testing** | Examine code or files without running them / test the running system (curl, ZAP, sandbox) |
| **Packing** | Compressing or encrypting code so its contents are hidden from simple inspection |
| **False positive / false negative** | An alert on harmless activity / a missed real attack |

---

# Topics

## 1. Cybersecurity foundations

### CIA triad ★★★

💡 *The three goals of information security.*

| Goal | Question | Example controls |
|---|---|---|
| **Confidentiality** | Who can see it? | Access control, encryption |
| **Integrity** | Can it be trusted? | Hashes, digital signatures, audit trails |
| **Availability** | Is it there when needed? | Backups, redundancy, capacity planning |

The goals can conflict (emergency records must be fast to reach; therapy notes need tight access), and a control can backfire (a strict password policy leads people to write passwords down).

### Threat, vulnerability, impact, risk ★★★

```text
Threat ──exploits──> Vulnerability ──leads to──> Impact
(internet scanning)  (admin API with no login)   (records read or changed)

Risk ≈ likelihood × impact      (for comparing and prioritising, not an exact number)
```

- **Attack surface** = *where* contact is possible (interfaces, inputs, identities, dependencies). **Attack vector** = *how* it is used. The login form is surface; credential stuffing (reusing leaked username/password pairs) is the vector.

### Threat actors and motives ★

| Actor | Goal |
|---|---|
| Cybercriminals | Money: theft, fraud, extortion |
| State-linked groups | Intelligence, influence, disruption; patient and persistent |
| Insiders | Already trusted; malicious, coerced or simply mistaken |
| Opportunists | Scan widely, exploit whatever they find |

Motive is a **hypothesis**, not attribution. It predicts the target, the tempo and what detection will look like.

### Layered defence and zero trust ★★

```text
attack ──> [ Prevent ] ──if it fails──> [ Detect & respond ] ──if it fails──> [ Recover ]
           patching, MFA,                 monitoring, alert                     tested backups,
           least privilege                review, response                      recovery plans
```

**Zero trust** is a set of principles, **not a product**: network location earns no trust; authorise each access explicitly using identity, device and context; grant least privilege; keep re-checking.

### HSE ransomware, 2021 ★★

💡 *Ireland's public health service; the attack forced it to shut down its IT systems.*

```text
18 Mar 2021            31 Mar                              14 May
──────●───────────────────●───────────────────────────────────●──────>
  Phishing email       Antivirus DETECTS activity but is   Ransomware:
  → foothold           in MONITORING MODE: blocks nothing  services down
```

All three CIA goals were hit. **Lesson:** detection without response does not stop an attack, and an incident is a sequence of stages.

---

## 2. Threat modelling

💡 *A structured way to understand a system, find how it could fail or be misused, and decide what to do. Most valuable during design; repeat when the system changes.*

### Shostack's Four Questions ★★★

```text
1. What are we working on?    ──> scope, users, data, boundaries
2. What can go wrong?         ──> data flows, trust boundaries, STRIDE
3. What are we going to do?   ──> choose and justify a response
4. Did we do a good job?      ──> review coverage and assumptions
   └──── repeat when the system or design changes ────┘
```

🧠 **"Work, Wrong, Do, Done."**

### A simple system model ★★

```text
   untrusted     ┊        server side (trusted)
[Browser] ──note─┊──> (Web app) ──> [Database]
  actor          ┊     process       data store
                 ┊        └──> {Payment API}  external system
          trust boundary = where data crosses into a different level of trust
```

List the parts, describe each data flow (source, destination, data, identity, privilege change), mark trust boundaries, and record assumptions. Every finding ends in a **documented decision**.

### STRIDE ★★★

💡 *Six threat types; each breaks one security property.*

| Threat | Breaks | Example |
|---|---|---|
| **S**poofing | Authentication | Reusing a stolen session token |
| **T**ampering | Integrity | Changing an account ID to edit another record |
| **R**epudiation | Accountability | Deleting a record with no trustworthy audit event |
| **I**nformation disclosure | Confidentiality | Changing a URL to read another user's record |
| **D**enial of service | Availability | Huge uploads fill storage ("what is finite?") |
| **E**levation of privilege | Authorisation | Sending `role=admin` |

STRIDE finds threat **types**; it does **not** rank them. A good threat names **who + action + target + consequence**.

### Four responses ★★★

**Eliminate** (remove the feature) · **Mitigate** (reduce likelihood or impact) · **Transfer** (insurer or provider; oversight stays with you) · **Accept** (with a reason and a named owner). 🧠 **"Every Mistake Teaches Answers."**

---

## 3. Data hiding

### Steganography vs cryptography ★★★

💡 **Steganography** hides *that* a message exists, inside an innocent carrier such as an image. **Cryptography** hides *what* it says, so only key holders can read it.

- Steganography alone gives **no confidentiality**; the two can be combined.
- **Techniques:** spatial / LSB (change the lowest bit of pixel values), transform-domain (change DCT or wavelet coefficients), spread-spectrum (spread the signal thinly).
- **LSB:** 44 = `0010110[0]` → embed 1 → `0010110[1]` = 45. Re-saving as lossy JPEG can destroy the payload.
- **Steganalysis** (detection) layers checks: file properties, statistics, visual artefacts, context. Compare hashes with an original if one exists.

### Entropy ★★

💡 *How unpredictable data is: 0 bits (always the same) · 1 bit (fair coin) · 8 bits (maximum per byte).*

High entropy suggests compressed, encrypted, packed or random data. It is a **clue, not a verdict**.

### NTFS alternate data streams (ADS) ★★

💡 *A hidden extra data "compartment" attached to a file on NTFS.*

```text
report.csv                  <- what a basic listing shows
 ├── (default stream)       <- the only stream a normal hash covers
 ├── :review                <- named stream (dir /r, Get-Item -Stream *)
 └── :Zone.Identifier       <- legitimate: where a download came from
```

An ADS is **not suspicious in itself** and does not run on its own. Steganography hides data *inside* the content; an ADS is a *separate* stream.

---

## 4. OWASP Top 10 (2025)

💡 *OWASP's ranked list of the ten most critical web application security risks.*

🧠 **"All My Students Can Improve During Autumn If Learning's Easy."**

| # | Category | Plain words | Lecture example | Key defence |
|---|---|---|---|---|
| A01 | Broken **A**ccess Control | Reaching data without permission | First American: change the URL number | Server checks user, resource and action on every request |
| A02 | Security **M**isconfiguration | Settings expose too much | Default admin password | Secure baseline |
| A03 | Software **S**upply Chain Failures | Risk from suppliers and builds | SolarWinds | Inventory and verify components |
| A04 | **C**ryptographic Failures | Data poorly protected | LinkedIn: unsalted SHA-1 | Password hashing; HTTPS |
| A05 | **I**njection | Input changes a query, command or page | MOVEit SQL injection; XSS | Parameters; output encoding |
| A06 | Insecure **D**esign | A rule missing from the design | Ticket bots; weak recovery | Misuse cases; test business rules |
| A07 | **A**uthentication Failures | Identity not reliably established | 23andMe credential stuffing | MFA, throttling, session expiry |
| A08 | Software or Data **I**ntegrity Failures | Code or data accepted unverified | Codecov: hash mismatch | Verify origin and integrity |
| A09 | Security **L**ogging and Alerting Failures | Events not noticed or acted on | Equifax: expired certificate | Alerts with an owner |
| A10 | Mishandling of **E**xceptional Conditions | Errors cause unsafe behaviour | MFA fails open | Fail closed, roll back |

**Close pairs:** A07 "who are you?" vs A01 "what may you access?" · A03 the whole supply chain vs A08 *this* artifact · A06 never designed vs a bug built wrong · parameters protect the database, encoding protects the browser.

---

## 5. Security signals and evidence

💡 *Reading the traces a system leaves (logs, file metadata, registry) to explain what happened, without overclaiming.*

### Observe → Interpret → Test ★★★

| Step | What you do |
|---|---|
| **Observe** | Cite the exact record: file, event, account, source, **UTC** time |
| **Interpret** | State a hypothesis and why the combination is unusual |
| **Test** | Check an **independent** source (process, network, endpoint) |

```text
10:14–10:16  3 failed network logons        (4625, type 3)
10:18        success, same account+source  (4624)
10:21        new startup entry             (Run key)
10:24        new USB storage device        (USBSTOR)
             => warrants investigation; does NOT prove malware or theft
```

### File type checks ★★

**Extension** (a claim) → **signature / magic bytes** (first bytes match a format) → **parser** (whole structure valid) → **SHA-256** (unchanged vs a trusted baseline). A mismatch → hold or quarantine under policy and record why. Unknown is **not** malware; a matching signature is **not** proof of safety.

### Windows events ★★★

| Item | Meaning |
|---|---|
| **4624 / 4625** | Logon succeeded / failed |
| **Logon type 2 / 3 / 10** | Local (keyboard) / network / remote desktop |
| **4625 sub status** | `0xC000006A` wrong password · `0xC0000064` name does not exist · `0xC0000234` locked out · `0xC0000072` disabled |
| **4688** | Process creation (only if auditing is on; command line is a separate setting) |
| **Run keys** | Start programs at sign-in; persistence technique **MITRE ATT&CK T1547.001** |
| **USBSTOR** | A USB storage device was seen, **not** that a file was copied |

**No audit, no evidence:** if logon auditing is off (`auditpol`), the event is never written and no tool can find it.

### Timelines and application logs ★★

- **Normalise to UTC before sorting.** Keep the original time and offset too: 08:40 +01:00 = **07:40 UTC**.
- A good log entry: clear time, action, outcome, resource, request ID. **Never** passwords or tokens.
- A **missing** entry does not prove nothing happened (audit settings, retention, permissions).

---

## 6. NTFS security analysis

💡 *NTFS is the default Windows file system. Its metadata records which files exist and how they changed.*

### Structures ★★

```text
disk image → partition → volume → MFT record → attributes ($SI 0x10, $FN 0x30, $DATA 0x80)

File position (VCN):     0       1       2
                         │       │       └─────────────┐
Volume position (LCN): [120]   [121]   ...           [900]
Last cluster:  |#########.........|   # data   . slack (allocated, not content)
```

| Term | Meaning |
|---|---|
| **Cluster** | Smallest unit of space allocated (e.g. 4,096 bytes) |
| **MFT record** | One per file (usually 1,024 bytes). `4128:7` = record 4128, sequence 7 |
| **Resident / nonresident** | Data inside the record / in clusters located by **data runs** |
| **VCN / LCN** | Position in the file / position on the volume |
| **Slack** | Allocated space after the file's end |

### Timestamps: SI vs FN ★★★

$STANDARD_INFORMATION holds the common timestamps (easier to change); $FILE_NAME holds a second set stored with the name. **A mismatch → investigate** (copy, restore, application behaviour or tampering). It does not prove tampering.

### Journals and deletion ★★

| Source | Shows | Limit |
|---|---|---|
| **$MFT** | Records, names, allocation state | Unused records may lose content |
| **$UsnJrnl:$J** | Which changes happened (rename = OLD_NAME + NEW_NAME, same reference) | **Not who or which process**; limited retention |
| **$LogFile** | File-system consistency and recovery | Not a history of user actions |

**Deletion** only flips the record's in-use flag, removes the directory entry and frees the clusters in $Bitmap; the bytes are not wiped.

```text
record + content intact ──> full recovery (name, times, content)
record only             ──> prove it existed and was deleted; content gone
content fragments only  ──> no name or times; recover by file carving
```

Deletion guarantees neither recovery nor erasure; cluster reuse, TRIM and encryption reduce what is left. FAT32 marks a deleted entry with **0xE5**. FAT32 and exFAT have no ACLs, ADS or journal.

---

## 7. Information disclosure and safe failure

💡 *Disclosure: an application reveals data to someone who shouldn't have it. Safe failure: when something breaks, reveal nothing and allow nothing.*

Five leak routes: **Responses, Errors, Login, Source, Logs.** 🧠 **"Real Engineers Log Secrets Loosely."**

### Response properties ★★★

```text
JSON sent:  displayName  course │ email  studentNumber  accountStatus  recoveryToken
Page shows: displayName  course │ (not shown, but the client still received them)
```

```text
DATA STORE ──> APPLICATION ──> REPRESENTATION ──> DELIVERY
needed for     may THIS person  only intended      headers and caches
this task?     see each value?  fields in output?  don't widen access?
```

The client receives **everything** sent. Build a **response contract (allowlist)** of fields: does the client **Need** it, which **Audience**, what **Permission**? Object level = "may you see this record?"; property level = "which fields?" (BOPLA, OWASP API3).

### Safe errors ★★

```text
           ┌──> USER:  "We could not complete that request. Reference: R7Q2."
Failure ───┤           no stack trace, query, paths or versions
           └──> TEAM LOG:  R7Q2 + event, time, technical context (no secrets)
```

### Username enumeration ★★★

💡 *Working out which accounts exist from how the login page responds.*

Different messages leak it (CWE-204), and so can **timing**:

```text
unknown user ──> rejected at once ............ fast
real user    ──> slow password check ......... slow   <- a repeatable gap reveals real accounts
```

Fix: an established login flow doing comparable work for both, attempt limits, monitoring. One slow response proves nothing; a repeatable gap does.

### Secrets and Git ★★★

- Keep keys out of source; use server configuration or a secret store; **stop if a key is missing** (no fallback value).
- **Git keeps history:** a key deleted in a later commit is still in the earlier one and **still works**. `.gitignore` only affects untracked files. An exposed `.git` folder reveals source and history.
- **Leaked secret, in order.** 🧠 **"Can Robbers Inspect Code?"**

```text
CONTAIN ──────────> REVOKE / ROTATE ──────> INVESTIGATE ─────────> CLEAN
block access to     kill the old value;     check logs for use;    remove from history
the exposed files   issue a new one         preserve evidence      and other copies
          (revoke before cleaning: copies already taken still work until the key is killed)
```

### Logging and failing closed ★★

Log selected fields (event, user, result, time), never passwords, tokens or whole forms. **If permission can't be checked, refuse**, and decide before data leaves.

---

## 8. Malware and ransomware

💡 *Malware is software made to harm or misuse a system, its data or users. Ransomware blocks access and demands payment.*

### Categories ★★★

```text
How it SPREADS     virus (needs a host)  ·  worm (spreads alone)
How it PRESENTS    Trojan (looks legitimate)
What it DOES       backdoor (gives access)  ·  rootkit (hides activity)
What it's FOR      ransomware (blocks access, demands payment)
```

**Ransomware-as-a-Service (RaaS):** developers rent the malware to affiliates, who buy footholds from **initial access brokers**, then steal data, disable backups and encrypt. Labels overlap (a Trojan can deliver ransomware). **Polymorphic** changes its wrapper; **metamorphic** rewrites its code. One exact hash catches only one version.

### Delivery and social engineering ★★

Macros, document-reader exploits and links; impersonation and fake login pages. Verify through a **channel you already know**, never one given in the message.

### Detection ★★★

| Method | How | Limit |
|---|---|---|
| **Signature / hash** | Matches known samples | Misses new variants |
| **Heuristic** | Rules about suspicious traits | False alarms |
| **Behavioural** | Watches actions (mass file rewrites, persistence) | Context matters (backup software) |
| **Static analysis** | Inspect without running | Packing hides content |
| **Dynamic analysis** | Run in a sandbox | Quiet ≠ harmless; malware may wait |

A **digital signature** shows who signed it and that it is unchanged, **not** that it is harmless.

### Ransomware, backups and recovery ★★★

```text
encrypt live data ──> AVAILABILITY      (a backup restores this)
copy / steal data ──> CONFIDENTIALITY   (a backup does NOT undo this)
alter records     ──> INTEGRITY
```

- **Double extortion:** encrypt the data *and* threaten to publish a stolen copy.
- Only a **restore test** proves a backup works; a sync copy can copy the damage, so keep versions.
- Paying, deleting the malicious file or renaming extensions back does **not** remove the attacker or decrypt data.
- **Forensics:** link the file to processes, accounts, network destinations and persistence.

---

## 9. Authentication and password storage

💡 **Authentication** proves who you are. **Authorisation** decides what you may do. Password storage makes a stolen password table as useless as possible.

### Three separate checks ★★★

Login → **authentication** · next request → **session validation** · results page → **authorisation**. A correct password does not grant access to every record. An IP address is not an identity.

### Storing passwords ★★★

| Operation | What it does | Use |
|---|---|---|
| **Encryption** | Two-way; a key recovers the original | Data you must read later |
| **Hashing** | One-way fingerprint | Checking a file is unchanged |
| **Password hashing** | Salted, **deliberately slow** | Checking a password |

- **Salt** = random value per password: equal passwords hash differently; defeats precomputed (rainbow) tables. It adds **no cost**; cost comes from the algorithm.
- **HTTPS** protects the password in transit; **password hashing** protects the stored copy.
- **Adobe 2013:** passwords encrypted without salt plus plain hints; 3,011 accounts shared one value. Lesson: salted, costly hashing and a reset flow instead of hints.

```text
SAVE    password ──> new random salt ──> Argon2id(password, salt, costs) ──> store hash + salt + settings
VERIFY  attempt  ──> load record ──> Argon2id(attempt, STORED salt, STORED costs) ──> equal?
        (nothing is ever decrypted)
```

### Argon2id ★★★

💡 *A password-hashing algorithm that is deliberately slow and memory-hungry, so every guess is expensive.*

```text
$argon2id $v=19 $m=65536,t=3,p=4 $<salt> $<hash>
 │         │     │                 └ Base64 ┘  (an encoding, not encryption)
 │         │     └ m = memory (64 MiB), t = passes (3), p = lanes (4)
 │         └ version 19 = 0x13, not a year
 └ algorithm
```

Lecture example = RFC 9106 low-memory profile. Lab = OWASP minimum (19 MiB, t=2, p=1). SHA-256 is unsuitable because it is fast. Argon2id is a hybrid of Argon2i (side-channel resistant) and Argon2d (trade-off resistant).

---

## 10. Sessions, cookies and access control

💡 *A session lets the server recognise a signed-in user on later requests. Access control decides what that user may do.*

### From password to session ★★★

```text
Browser                                          Server
   │── sign in (password, HTTPS) ───────────────────>│ verify, create session
   │<── Set-Cookie: opaque random session ID ────────│
   │── later request, Cookie: ID (never password) ──>│ 1. session valid?            no -> 401
   │                                                 │ 2. allowed for this record?  no -> 403
   │<── 200 + only the permitted fields ─────────────│
```

The session ID is a **credential**: keep it out of URLs and logs, issue a new one at login, and **revoke it on the server** at logout.

### Cookie attributes ★★★

| Attribute | Effect |
|---|---|
| **Secure** | Sent only over HTTPS |
| **HttpOnly** | JavaScript can't read it; **does not stop XSS** |
| **SameSite** | Whether the cookie goes with requests from other sites (below) |
| **`__Host-` prefix** | Requires Secure, Path=/ and no Domain |
| **Max-Age=1800** | 30 minutes |

```text
Request arrives from...                     Strict    Lax      None; Secure
your own site                               sent      sent     sent
another site: user clicks a normal link     -         sent     sent
another site: hidden form POST              -         -        sent*
your site inside another site's iframe      -         -        sent*
                                            * unless the browser blocks third-party cookies
```

Lax suits a normal shop: users arriving from links stay signed in, while cross-site form posts lose the cookie.

**Site vs origin:** origin = scheme + host + port; site = scheme + registrable domain. `shop.cedar.example` and `help.cedar.example` are same-site, different origins.

**CSRF:**

```text
evil page (hidden form) ──> victim's browser ──POST /refund + session cookie──> shop server
                                                 (real agent's browser, so the role check passes)
```

Defences: validated CSRF tokens, origin checks, no state change on GET; SameSite only as an extra layer.

### Access control ★★★

💡 *The server's decision about who may do what to which resource, checked on every request.*

```text
               ^  VERTICAL (API5, BFLA): a customer performs a support-only refund
Lina (7201) ───┼──────> HORIZONTAL (API1, IDOR/BOLA): reads Omar's order 7202
               ·  PROPERTY (API3, BOPLA): the right record, a forbidden field
```

- An ID says **which** object, not **who** may access it. Correct check: `account.id === order.ownerId` **OR** `role === "support"`, from trusted server-side data.
- Hidden buttons and random IDs are **not** access control. Random IDs still leak through history, Referer headers, emails and logs.
- Status codes: **401** no valid session · **403** authenticated but refused · **409** conflict (e.g. a second refund).
- **First American, 2019:** changing a document number exposed over 800 million images.

---

## 11. SQL injection

💡 *A failure to keep data separate from database instructions: input changes the structure of the SQL query (CWE-89).*

### How it works ★★★

```sql
-- built by joining text: the input  ' OR 1=1 --  becomes part of the SQL
SELECT id, surname FROM employees
WHERE department_id = 10 AND surname LIKE '%' OR 1=1 -- %'
```

🧠 **"Quote, OR, Comment":** the quote ends the string, `OR 1=1` is always true, `--` comments out the rest. AND binds before OR, so the department filter is bypassed. The same trick on a login (`admin' -- `) removes the password check.

**Forms:** visible results (extra rows, `UNION`) · blind (inferred from content or timing differences) · second-order (a stored value used unsafely later).

### The fix ★★★

```javascript
const stmt = db.prepare("SELECT id, surname FROM employees WHERE department_id = ? AND surname LIKE ?");
const rows = stmt.all(userDepartment, "%" + term + "%");   // values bound separately, treated as data
```

- **Bind every value** through the driver. Calling `prepare()` after inserting input does not help.
- **Map structural choices** (sort column, ASC/DESC) to a fixed allowlist; placeholders cannot stand in for identifiers.
- **Check every query path:** ORM raw queries, custom filters, reports.
- **Supporting layers:** least-privilege database account (read-only for reporting), concise errors with a correlation ID, patching. A WAF or banning apostrophes is not the fix.
- **Binding is not authorisation:** results must still stay within the user's permitted records.
- **Test:** a real name like O'Connor works; an unsupported sort is rejected; the attack string is treated as text.
- **Incidents:** TalkTalk 2015 (156,959 customers, £400,000 fine) · MOVEit 2023 (CVE-2023-34362, CL0P).

---

## 12. OS command injection

💡 *Untrusted input reaches a command interpreter (shell), so extra operating-system commands run with the server's privileges (CWE-78).*

```text
Input "8.8.8.8; id"  ──>  "ping -c 2 8.8.8.8; id"  ──shell parses──>  ping, then id   (injected)
Input "8.8.8.8; id"  ──>  ["ping","-c","2","--","8.8.8.8; id"]  ──no shell──>  one argument (safe)
```

Shell operators: `;` (run next anyway) · `&&` (run next if first succeeds) · `&` (background).

**The fix ★★★**
1. **Prefer a library** to a shell command (e.g. an image library instead of calling a converter).
2. If a process is needed, **fix the executable** and pass **arguments individually** with the shell disabled (`shell=False`).
3. **Keep `--` and validate the value** (e.g. as a hostname), so it can't become an option (option injection).
4. **Constrain the worker:** non-root, limited files, timeouts, size limits; a failed job is not marked complete. These reduce impact but do **not** fix the injection.
5. **Test:** a filename with spaces arrives as one argument; unsupported options are rejected; timeouts are handled.

Same principle as SQL injection: **keep data apart from instructions.**

---

## 13. Ethical hacking and the penetration test

💡 *A penetration test is a commissioned, authorised assessment that tries to find and prove weaknesses so they can be fixed.*

```text
AGREE ──────────────────> TEST ─────────────────────> REPORT ───────────> RETEST
written authorisation     work to objectives          asset, condition,   agree owners/dates,
scope + stop conditions   observation ≠ conclusion    evidence, impact,   retest the fix,
evidence-handling plan    minimise personal data      fix, priority       record open items
```

- **Authorisation:** written; names the system owner, objectives and the people allowed to test. Testing without permission is an offence (Ireland: Criminal Justice (Offences Relating to Information Systems) Act 2017).
- **Scope:** assets, time window, permitted methods, exclusions, contacts, who can pause the test.
- **Evidence:** a scanner alert is a **lead**, not a finding. Record what was confirmed and what is uncertain. Capture enough to show impact, no more personal data than needed.
- **Report:** each finding states the affected asset, the observed condition, the evidence, the likely impact and the recommended fix; prioritise by asset importance, reachability and data at risk.

---

## 14. Malware artefacts and indicators of compromise

💡 *An artefact is a trace you can examine. An indicator of compromise (IoC) is a trace or pattern used to look for a suspected compromise. Its value depends on context and corroboration.*

| Source | Examples | Caution |
|---|---|---|
| **Files** | Hashes, paths, filenames, signer | A hash identifies one exact file only |
| **Host** | Process creation, services, scheduled tasks (execution, persistence) | Record host, user and time |
| **Network** | DNS lookups, connections | Shared infrastructure and normal services look similar |

```text
unfamiliar file ──> process started from it ──> outbound connection ──> new scheduled task
     (weak alone)                      (stronger together, on one timeline)
```

- **Correlate on a timeline** before deciding; one filename alone means little.
- Record **provenance and confidence** (source, collection time, reasons).
- Consider **legitimate explanations** (approved software, expected behaviour).
- Search telemetry across hosts, validate each alert in context, and **reassess stale** domains and IP addresses.

---

## 15. Writing YARA rules

💡 *YARA matches patterns in files or memory. A rule states which evidence to look for and how to combine it. It reads bytes; it never runs the file.*

```text
rule Tarn_Marker
{
    meta:                                  // notes for people; never affects a match
        description = "Tarn configuration marker"
    strings:                               // patterns to find, each named with $
        $cfg = { DE C0 AD 0B ?? ?? 54 4E }
    condition:                             // true or false: the file matches only when true
        uint16(0) == 0x5A4D and filesize < 200KB and $cfg
}
```

### Three kinds of string ★★★

| Kind | Example | Use |
|---|---|---|
| **Text** | `"TARN" nocase` · `"Global" wide` | Modifiers: `nocase`, `wide`, `fullword`, `xor` |
| **Hex** | `{ DE ?? ?? 54 }` · `{ DE [2] 54 }` · `{ DE ( 01 \| 02 ) }` | Wildcard `??`, jump `[2]`, choice `( \| )` |
| **Regex** | `/TARN-[0-9A-F]+/` | A value with a known shape, e.g. a mutex name |

Use the **strictest kind that still covers the family**: every wildcard lets more harmless files match.

### Conditions ★★★

| Condition | Means |
|---|---|
| `uint16(0) == 0x5A4D` | File starts with **MZ**: a Windows program |
| `filesize < 200KB` | Small files only |
| `$a at 0` · `$a in (0..1024)` | At an exact place, or inside a range |
| `#a >= 3` | The string appears 3 or more times |
| `2 of ($a, $b, $c)` · `any of them` | Counts and sets |
| `$a and not $b` | Combine with and, or, not |

"TARN" anywhere is a **weak** claim; "TARN" inside a small Windows program is a **strong** one. A lazy condition (`any of them`) is how a rule ends up matching a text report.

### Modules: describe structure and behaviour ★★

```text
import "pe"                                   import "math"
pe.imports("kernel32.dll","WriteProcessMemory")    pe.number_of_imports < 3
pe.imports("kernel32.dll","CreateRemoteThread")    section entropy > 7.5   (near 8 = packed)
pe.imports("wininet.dll","InternetOpenA")
```

- **Imports last longer** than strings: renaming a mutex is one line of code; dropping the ability to write into another process means rewriting the program. Require **all three**: a debugger legitimately uses the first two.
- **Packed samples** hide their strings, so describe the shape instead: few imports and a high-entropy section. A harmless compressed program looks similar, so add a distinguishing trait.

### Tuning, speed and lifespan ★★★

```text
WRITE from samples ──> RUN ON BAD (find misses) ──> RUN ON GOOD (find false alarms) ──> ADJUST one thing, re-run all
```

- **False positive** = a harmless file matched. **False negative** = a harmful file missed. Tuning decides which mistake costs more where the rule runs.
- Keep a **goodware set** (normal programs, installers, documents from where the rule will run).
- **Speed:** cheap checks first (size, first two bytes); avoid very short strings; regex last and anchored; test on a large folder.
- **Lifespan:** shared family traits, not one sample's quirks; family, date and reference in `meta`; small named rules combined (`rule Family { condition: Marker or Imports or Packed }`).
- *A rule that fits one sample exactly is a slow way of writing its hash.*

### What a match means ★★★

| A match means | A match does NOT mean |
|---|---|
| The file has the traits described; worth a closer look; may belong to a known family | The file is malicious; the file has run |

**A miss does not mean the file is safe.** Check origin, signer and host activity before deciding.

---

## 16. Automating security tasks

💡 *Using scripts and rules to process security data at scale, with a person kept for uncertain or high-impact decisions.*

### What to automate ★★★

| Automate | Keep a person involved |
|---|---|
| Collecting and parsing the same logs daily | Uncertain or high-impact cases |
| Checks with a clear pass/fail and countable errors | Acting against a user on thin evidence |
| Decisions you can recover from | Anything hard to undo |

**Give every alert an owner.** Target (2013): alerts were reportedly raised but not acted on. *A detection that nobody owns protects nobody.*

### Reading logon failures ★★★

4625 fields: target account, source address (context, not a person), logon type, sub status (`0xC000006A` bad password, `0xC0000064` unknown account).

| Pattern | Consistent with |
|---|---|
| One account, many failures, one source, short time | Password guessing |
| Many accounts, few failures each, one source | **Password spraying** |
| Failures for names that don't exist | Name guessing or typos |
| A few failures, then success | A forgotten password |
| Many people, one address | A busy office (shared address) |
| One failure every 30 minutes | A job with a stale password |

**Where you count decides what you see** (per account, per source, over time). These patterns are consistent with a cause, not proof.

### Building a detection ★★

```text
parse each line into fields ──> count lines that fail to parse ──> group (e.g. per source IP)
  ──> propose a rule ──> test on ordinary AND suspicious data ──> state its errors and blind spots
```

- **Every rule has two errors.** Measure both:

```text
                      rule ALERTS              rule stays QUIET
real attack           true positive            FALSE NEGATIVE (missed attack)
normal activity       FALSE POSITIVE (noise)   true negative
```

- **Regex example:** encoded PowerShell (`-e`, `-enc`, `-encodedcommand` + Base64 text) finds a *feature*, not malice. Context adds evidence (PowerShell started by Word or Excel).
- **4688 command lines** are empty unless auditing and the command-line policy are both on; they may contain passwords, so protect the log. Missing data = a collection gap.
- **A detection rule is code:** Cloudflare (2 July 2019) — one badly written regex exhausted CPU and caused a 27-minute outage. Test, limit and roll out in stages.
- **Sigma** is a shared format for log detection rules (log source, detection, condition, false positives, level).

### Logging and detection (Week 11 lab) ★★★

**Log the events an investigator needs:** failed **and successful** logins, access denied (with the reason: not signed in, not staff), admin actions (price changes), password-reset requests. Each line answers **who, what, when, from where**; never a password or reset code.

```text
visitor ──> PROXY (10.77.0.2) ──> APP     without a fix: every log line shows the proxy's address
proxy adds   X-Forwarded-For: <visitor>   app trusts exactly ONE proxy (trustProxy: 1)  -> real address
trustProxy: true  -> the app believes the whole header, which the visitor can write
                  -> the attacker hides behind made-up addresses and an innocent source is blamed
```

**Improving a detector** (each step measured on known answers):

| Rule | Result |
|---|---|
| ≥ 10 failures per source | Catches attackers, but flags the office and the stale-password job |
| + **time window** (rate, not total) | Fewer false alarms; the office and job still flagged |
| + **distinct accounts** (≥ 3 accounts = sprayer, or 2× threshold = guesser) | Every attacker caught, 0 false alarms |
| + **failures then a success** | Shows **who got in**: the alert that matters most |

A detector is a **measurable rule**: count its misses and false alarms. A wrongly trusted input can aim your response at an innocent source.

### Static analysis tools (Week 10 lab) ★★

| Tool | Good at | Can't see |
|---|---|---|
| **ESLint** (security plugin) | Risky calls such as `exec`, `eval` | Data flow into SQL or templates |
| **Semgrep** | Project rules, e.g. request data reaching a DB call | Anything its rules don't describe |
| **Gitleaks** | Keys and tokens in files and Git history | Secrets that match no rule |
| **npm audit** | Libraries with known flaws | Whether your code uses the flawed function |

No tool finds everything. Missing checks, missing headers and order ownership need **dynamic testing** (curl, ZAP) or a reviewer. Treat each finding as a claim: **can outside data reach this line? Is it kept apart from the command? What harm could follow?**

---

*Good luck in the exam.*
