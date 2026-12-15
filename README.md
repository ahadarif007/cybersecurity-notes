# CSSP Revision Notes: Cybersecurity and Secure Programming

*Plain-language revision notes for the written final assessment. They focus on the 20% of the material that answers most
questions.*

> **About these notes.** A summary of the module's lecture notes (CSSP Lecture Notes to
> date), [slides](CSSP%20Complete%20Lecture%20Slides.pdf) and labs. Real organisations (HSE, Adobe, First American,
> Target, Cloudflare and others) are incidents discussed in lectures. Cedar Home, Riverton Live, Tallow Hill Coffee and
> the people named in examples are fictional lab scenarios.

**Final assessment:** Tuesday 15 December 2026, 2.00–4.00 pm, Room 470. Closed book, 25% of the module.
See the [exam plan](#exam-plan).

**Priority:** ★★★ know it well enough to explain it · ★★ know the main idea · ★ background

---

## Contents

**Start here:** [Exam plan](#exam-plan) · [The 80/20 core](#the-8020-core) · [How to write a strong answer](#how-to-write-a-strong-answer) · [Key terms](#key-terms-used-throughout)

**Topics**

1. [Cybersecurity foundations](#1-cybersecurity-foundations)
2. [Threat modelling](#2-threat-modelling)
3. [Data hiding](#3-data-hiding)
4. [OWASP Top 10 (2025)](#4-owasp-top-10-2025)
5. [Security signals and evidence](#5-security-signals-and-evidence)
6. [NTFS security analysis](#6-ntfs-security-analysis)
7. [Information disclosure and safe failure](#7-information-disclosure-and-safe-failure)
8. [Malware and ransomware](#8-malware-and-ransomware)
9. [Authentication and password storage](#9-authentication-and-password-storage) (
   includes [Argon2id](#argon2id-what-it-is-and-why-))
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

## Exam plan

**Six questions; answer four, two from each section.** Each is worth 25 marks and has four parts: answer all four.
Section A is Cybersecurity (Questions 1–3); Section B is Secure Programming (Questions 4–6).

| Time      | What to do                                                                            |
|-----------|---------------------------------------------------------------------------------------|
| 2.00–2.10 | Read all six questions; choose two from A and two from B                              |
| 2.10–3.50 | Four answers, **25 minutes each** (about 6 minutes a part). Move on when time is up   |
| 3.50–4.00 | Review: every part answered, units and working shown, diagrams labelled               |

| Named in the exam email                                                                    | Topics here |
|--------------------------------------------------------------------------------------------|-------------|
| **Threat modelling and risk:** data flows, STRIDE, CIA, prioritising, residual risk        | 1, 2        |
| **File evidence and data hiding:** UTC, logs, MFT, USN, ADS, steganography, hashes, entropy | 3, 5, 6     |
| **Malware and ransomware:** IoCs, data theft, YARA, containment, recovery testing          | 8, 14, 15   |
| **Authentication and sessions:** salts, Argon2id memory, cookies, CSRF                     | 9, 10       |
| **Access control and safe failure:** OWASP, records/fields/actions, errors, logging        | 4, 7, 10    |
| **SQL and OS command injection:** parameters, allowlists, files and processes, testing     | 11, 12      |
| **Ethical hacking:** permission, scope, stopping, evidence, reporting, retesting           | 13          |

Topic 16 is not named in the email, so revise it last. Answers should be concise, explain each decision and show
calculations.

---

## The 80/20 core

Eight ideas sit behind most of the module. If an answer uses the right one, it is usually on track.

| # | Idea                                  | In one line                                                                                                                       |
|---|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 1 | **A clue is not proof**               | A record shows *what* happened on a system, not *who* did it or *why*. Say "warrants investigation" and name an independent check |
| 2 | **The server decides**                | The user controls the browser. Only server-side checks are enforced                                                               |
| 3 | **Hiding is not fixing**              | A hidden button, field or error, or a deleted key, still leaves the data or capability in place                                   |
| 4 | **Keep data apart from instructions** | Bind SQL parameters; pass an argument list with no shell; encode output for its destination                                       |
| 5 | **Layers, because controls fail**     | Prevent → Detect and respond → Recover. Detection without an owner protects nobody                                                |
| 6 | **Fail closed**                       | If permission can't be checked, refuse. Tell outsiders little; keep detail in protected logs                                      |
| 7 | **Contain and revoke first**          | A leaked key or a compromise: cut access and kill credentials before cleaning up                                                  |
| 8 | **Every tool and rule has limits**    | Say what it found, what it can't see, and how you tested it (false positives and misses)                                          |

*Idea 2 in the Week 4 lab:* a browser limit such as `max="2"` is bypassed with developer tools, `curl` or a proxy. The
server must validate with an allowlist and calculate prices and totals itself.

### Idea 1 in practice: what evidence shows, and what it can't

| Evidence                        | Shows                                       | Does NOT show                               |
|---------------------------------|---------------------------------------------|---------------------------------------------|
| 4625 failures then 4624 success | Logon attempts and a success for an account | Who was at the keyboard                     |
| Source IP address               | Where the connection came from              | A person's identity                         |
| New Run key                     | A program set to start at sign-in           | That it is malware, or when it was added    |
| USBSTOR entry                   | A USB storage device was connected          | That any file was copied                    |
| SHA-256 mismatch                | The bytes changed                           | Who changed them, when or why               |
| SI/FN timestamp mismatch        | An inconsistency                            | Tampering (copy or restore also explain it) |
| USN rename record               | A file object was renamed                   | Which person or process did it              |
| Valid digital signature         | Who signed it; unchanged since              | That it is harmless                         |
| Ransom note                     | The attacker's claims                       | What was really encrypted or stolen         |
| YARA match / IoC hit            | A pattern is present                        | Compromise, without corroboration           |

### Idea 4 in practice: keep data apart from instructions

| Interpreter | Unsafe: data joined into code   | Safe: data passed separately      |
|-------------|---------------------------------|-----------------------------------|
| Database    | `"... LIKE '%" + term + "%'"`   | `"... LIKE ?"` + bound value      |
| Shell       | `"ping " + host` (`shell=True`) | `["ping", "--", host]` (no shell) |
| Browser     | page HTML += comment            | output encoding for the context   |

---

## How to write a strong answer

Use the same five steps for almost any question. 🧠 **"What, Why, Example, Limit, Fix."**

| Step        | What to write                                                              |
|-------------|----------------------------------------------------------------------------|
| **What**    | Define the term in one sentence                                            |
| **Why**     | Why it matters: which CIA goal or which harm                               |
| **Example** | A lecture case or lab scenario (HSE, Adobe, First American, Lina and Omar) |
| **Limit**   | What it does *not* show or prevent                                         |
| **Fix**     | The control, placed where it is enforced (usually the server)              |

**For evidence or scenario questions:** what the record **shows** → what it **can't show** → what you would **check next**.

**For "compare" questions:** one line each, then the deciding difference (e.g. authentication = who you are;
authorisation = what you may do).

**Precise wording earns marks.** Prefer "reduces", "suggests", "consistent with" to "proves", "always", "eliminates".

---

## Key terms used throughout

| Term                                  | Meaning                                                                                                                |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| **Least privilege**                   | Give each user, account or process only the access its task needs                                                      |
| **Persistence**                       | A way for an attacker or program to survive a reboot (e.g. Run keys, scheduled tasks)                                  |
| **XSS** (cross-site scripting)        | Attacker script injected into a page that other users load                                                             |
| **CSRF** (cross-site request forgery) | Another site makes your browser send an unwanted, authenticated request                                                |
| **IDOR / BOLA**                       | Insecure Direct Object Reference / Broken Object Level Authorization: reading another user's record by changing its ID |
| **BOPLA**                             | Broken Object Property Level Authorization: reading or changing a field you shouldn't                                  |
| **WAF**                               | Web application firewall: filters HTTP traffic; an extra layer, not a fix for code                                     |
| **ORM**                               | Object-relational mapper: a library that builds SQL from code objects                                                  |
| **CWE / CVE**                         | Catalogue of weakness *types* / identifier for one specific known flaw                                                 |
| **MITRE ATT&CK**                      | Public catalogue of attacker techniques (e.g. T1547.001 = Run keys)                                                    |
| **Telemetry**                         | Security data collected from systems: logs, process, network and endpoint events                                       |
| **Static / dynamic testing**          | Examine code or files without running them / test the running system (curl, ZAP, sandbox)                              |
| **Packing**                           | Compressing or encrypting code so its contents are hidden from simple inspection                                       |
| **False positive / false negative**   | An alert on harmless activity / a missed real attack                                                                   |

---

# Topics

## 1. Cybersecurity foundations

### CIA triad ★★★

💡 *The three goals of information security.*

| Goal                | Question                 | Example controls                         |
|---------------------|--------------------------|------------------------------------------|
| **Confidentiality** | Who can see it?          | Access control, encryption               |
| **Integrity**       | Can it be trusted?       | Hashes, digital signatures, audit trails |
| **Availability**    | Is it there when needed? | Backups, redundancy, capacity planning   |

The goals can conflict (emergency records must be fast to reach; therapy notes need tight access), and a control can
backfire (a strict password policy leads people to write passwords down).

### Threat, vulnerability, impact, risk ★★★

![Threat exploits a vulnerability, which leads to an impact](diagrams/risk-chain.svg)

| Term              | Meaning                                        | Worked example: an admin API exposed to the internet      |
|-------------------|------------------------------------------------|-----------------------------------------------------------|
| **Threat**        | An actor or circumstance that could cause harm | Automated internet scanning finds the endpoint            |
| **Vulnerability** | A weakness the threat could exploit            | The endpoint has no authentication                        |
| **Impact**        | The harm if it happens                         | Records are read or altered                               |
| **Risk**          | Likelihood and impact considered together      | High priority: access is plausible and the impact is high |

**Risk ≈ likelihood × impact** supports comparison; it is not a precise measurement.

- **Attack surface** = *where* contact is possible (interfaces, inputs, identities, dependencies). **Attack vector** =
  *how* it is used. The login form is surface; credential stuffing (reusing leaked username/password pairs) is the
  vector. Likewise: file upload → malicious file; public API → broken object authorisation; dependency update →
  compromised package.

### Threat actors and motives ★

| Actor               | Goal                                                        |
|---------------------|-------------------------------------------------------------|
| Cybercriminals      | Money: theft, fraud, extortion                              |
| State-linked groups | Intelligence, influence, disruption; patient and persistent |
| Insiders            | Already trusted; malicious, coerced or simply mistaken      |
| Opportunists        | Scan widely, exploit whatever they find                     |

Motive is a **hypothesis**, not attribution. It predicts the target, the tempo and what detection will look like.

### Layered defence and zero trust ★★

![Layered defence: prevent, then detect and respond, then recover](diagrams/defence-in-depth.svg)

**Defence in depth** assumes any one control will fail, so the layers work together:

- **Prevent:** patching, strong authentication, least privilege.
- **Detect and respond:** find suspicious activity and contain it quickly.
- **Recover:** restore trusted service, then feed the lessons back into prevention.

**Zero trust** is a set of principles, **not a product**: network location earns no trust; authorise each access
explicitly using identity, device and context; grant least privilege; keep re-checking.

### HSE ransomware, 2021 ★★

💡 *Ireland's public health service; the attack forced it to shut down its IT systems.*

![HSE 2021 timeline: phishing, detection in monitoring mode, ransomware](diagrams/hse-timeline.svg)

Three stages: **access** (a malicious attachment gave a foothold) → **expansion** (the attacker moved through systems
and privileged accounts) → **impact** (data taken, systems encrypted or shut down).

- **Confidentiality:** data was copied out.
- **Integrity:** privileged accounts were compromised, so trusted systems could be changed.
- **Availability:** clinical and administrative services lost their systems.

**Lesson:** detection without response does not stop an attack, and an incident is a sequence of stages.

---

## 2. Threat modelling

💡 *A structured way to understand a system, find how it could fail or be misused, and decide what to do. Most valuable
during design; repeat when the system changes.*

### Shostack's Four Questions ★★★

![Shostack's Four Questions as a loop](diagrams/shostack-loop.svg)

| Question                                 | What you do                                                     | Output                                                      |
|------------------------------------------|-----------------------------------------------------------------|-------------------------------------------------------------|
| **1. What are we working on?**           | Set the scope: users, services, data, dependencies, connections | System model with trust boundaries and assumptions          |
| **2. What can go wrong?**                | Use STRIDE to find plausible misuse and failure                 | Specific threat statements                                  |
| **3. What are we going to do about it?** | Choose a response for each threat                               | Decision, owner, reason, remaining risk                     |
| **4. Did we do a good job?**             | Check coverage; verify controls in the design, code and tests   | Updated model; repeat when data, trust or privilege changes |

🧠 **"Work, Wrong, Do, Done."**

### A simple system model ★★

![System model with a trust boundary between browser and server](diagrams/system-model.svg)

List the parts, describe each data flow (source, destination, data, identity, privilege change), mark trust boundaries,
and record assumptions. Every finding ends in a **documented decision**.

### STRIDE ★★★

💡 *Six threat types; each breaks one security property.*

| Threat                     | Breaks          | Example                                           | Typical control                         |
|----------------------------|-----------------|---------------------------------------------------|-----------------------------------------|
| **S**poofing               | Authentication  | Reusing a stolen session token                    | MFA, secure sessions                    |
| **T**ampering              | Integrity       | Changing an account ID to edit another record     | Server-side checks, signatures          |
| **R**epudiation            | Accountability  | Deleting a record with no trustworthy audit event | Protected audit log                     |
| **I**nformation disclosure | Confidentiality | Changing a URL to read another user's record      | Access control, encryption              |
| **D**enial of service      | Availability    | Huge uploads fill storage ("what is finite?")     | Size and rate limits, quotas            |
| **E**levation of privilege | Authorisation   | Sending `role=admin`                              | Server-side role check, least privilege |

STRIDE finds threat **types**; it does **not** rank them. Likelihood and impact need a separate risk assessment.

**Threat statement = who + action + target + consequence.** Weak: "Broken access control." Strong: "An authenticated
user changes the record ID and reads another user's profile."

### Four responses ★★★

**Eliminate** (remove the feature) · **Mitigate** (reduce likelihood or impact) · **Transfer** (insurer or provider;
oversight stays with you) · **Accept** (with a reason and a named owner). 🧠 **"Every Mistake Teaches Answers."**

### Prioritise, test the control, record residual risk ★★★

💡 **Residual risk** *is the risk that remains after the control is in place. Someone with authority must accept it.*

Score likelihood and impact from 1 (low) to 3 (high), multiply, and treat the highest first. Example for an online shop:

| Threat                               | L × I before  | Control                     | Test that it works                                  | L × I after | Residual risk                       |
|--------------------------------------|---------------|-----------------------------|-----------------------------------------------------|-------------|-------------------------------------|
| Stranger uses the exposed admin API  | 3 × 3 = **9** | Require login and admin role | No session → 401; customer → 403; admin → works     | 1 × 3 = 3   | A stolen admin account still works  |
| Customer changes an order ID         | 3 × 2 = **6** | Server-side ownership check | Lina requests Omar's order → refused; her own → works | 1 × 2 = 2   | A new route may miss the check      |
| Huge uploads fill the storage        | 2 × 2 = **4** | Size limit and quota        | Oversized file → rejected; normal file → accepted   | 1 × 2 = 2   | Many accounts uploading together    |

- **Explain each score** in a few words (exposed to the internet? easy to do? how much data?). The scores only help you
  compare; they are not measurements.
- **Test both ways:** the attack is refused **and** normal use still works.
- **Record** the owner, the decision, the residual risk and a review date.

---

## 3. Data hiding

### Steganography vs cryptography ★★★

💡 **Steganography** hides *that* a message exists, inside an innocent carrier such as an image. **Cryptography** hides
*what* it says, so only key holders can read it.

- **Process:** message + carrier → embed (sometimes with a key) → **stego object**.
- Steganography alone gives **no confidentiality**. Combine them: encrypt the message first, then embed the ciphertext.
- **Techniques:** spatial / LSB (change the lowest bit of pixel values), transform-domain (change DCT or wavelet
  coefficients), spread-spectrum (spread the signal thinly).
- **LSB:** 44 = `0010110[0]` → embed 1 → `0010110[1]` = 45. Re-saving as lossy JPEG can destroy the payload.
- **Steganalysis** (detection) layers checks: file properties, statistics, visual artefacts, context. Compare hashes
  with an original if one exists. Simple checks can miss good embedding.
- **Uses:** watermarking and protecting people at risk, but also data exfiltration and hidden command-and-control
  messages. A suspicious carrier is a lead, not proof of intent.

### Entropy ★★

💡 *How unpredictable data is: 0 bits (always the same) · 1 bit (fair coin) · 8 bits (maximum per byte).*

High entropy suggests compressed, encrypted, packed or random data. It is a **clue, not a verdict**: ordinary JPEG and
ZIP files also score high.

- **Formula:** H(X) = − Σ p(x) log₂ p(x). With 256 equally likely byte values, log₂ 256 = 8 bits.
- **Limit:** it counts frequency and ignores order, so a repeating pattern can score well and still be predictable.
- **In code:** create keys, session IDs and reset tokens with a **CSPRNG** (cryptographically secure random number
  generator). A high entropy score does not make a value unpredictable.

### NTFS alternate data streams (ADS) ★★

💡 *A hidden extra data "compartment" attached to a file on NTFS.*

![An NTFS file with default and named streams](diagrams/ads-streams.svg)

An ADS is **not suspicious in itself** and does not run on its own. Steganography hides data *inside* the content; an
ADS is a *separate* stream.

- **Legitimate use:** `Zone.Identifier` records that a file was downloaded from the internet.
- **Abuse:** hiding files or payloads that a normal listing does not show.
- **Find it:** `dir /r`, PowerShell `Get-Item file.txt -Stream *`, or Sysinternals Streams. Then inspect the content and
  which process created it.
- **Limit of a hash:** a normal file hash covers only the default stream, so it can match while a named stream has been
  added.

---

## 4. OWASP Top 10 (2025)

💡 *OWASP's ranked list of the ten most critical web application security risks.*

🧠 **"All My Students Can Improve During Autumn If Learning's Easy."**

| #   | Category                                   | Plain words                            | Lecture example                                                | Key defence                                              |
|-----|--------------------------------------------|----------------------------------------|----------------------------------------------------------------|----------------------------------------------------------|
| A01 | Broken **A**ccess Control                  | Reaching data without permission       | First American: change the URL number                          | Server checks user, resource and action on every request |
| A02 | Security **M**isconfiguration              | Settings expose too much               | Toyota: cloud data exposed by settings; default admin password | Secure baseline, tested continuously                     |
| A03 | Software **S**upply Chain Failures         | Risk from suppliers and builds         | SolarWinds                                                     | Inventory and verify components                          |
| A04 | **C**ryptographic Failures                 | Data poorly protected                  | LinkedIn: unsalted SHA-1                                       | Password hashing; HTTPS                                  |
| A05 | **I**njection                              | Input changes a query, command or page | MOVEit SQL injection; XSS                                      | Parameters; output encoding                              |
| A06 | Insecure **D**esign                        | A rule missing from the design         | Ticket bots; weak recovery                                     | Misuse cases; test business rules                        |
| A07 | **A**uthentication Failures                | Identity not reliably established      | 23andMe credential stuffing                                    | MFA, throttling, session expiry                          |
| A08 | Software or Data **I**ntegrity Failures    | Code or data accepted unverified       | Codecov: hash mismatch                                         | Verify origin and integrity                              |
| A09 | Security **L**ogging and Alerting Failures | Events not noticed or acted on         | Equifax: an expired certificate stopped traffic inspection     | Alerts with an owner                                     |
| A10 | Mishandling of **E**xceptional Conditions  | Errors cause unsafe behaviour          | MFA fails open                                                 | Fail closed, roll back                                   |

**Close pairs:** A07 "who are you?" vs A01 "what may you access?" · A03 the whole supply chain vs A08 *this* artifact ·
A06 never designed vs a bug built wrong · parameters protect the database, encoding protects the browser.

---

## 5. Security signals and evidence

💡 *Reading the traces a system leaves (logs, file metadata, registry) to explain what happened, without overclaiming.*

### Observe → Interpret → Test ★★★

| Step          | What you do                                                       |
|---------------|-------------------------------------------------------------------|
| **Observe**   | Cite the exact record: file, event, account, source, **UTC** time |
| **Interpret** | State a hypothesis and why the combination is unusual             |
| **Test**      | Check an **independent** source (process, network, endpoint)      |

![Windows evidence on one timeline](diagrams/evidence-timeline.svg)

### File type checks ★★

**Extension** (a claim) → **signature / magic bytes** (first bytes match a format) → **parser** (whole structure
valid) → **SHA-256** (unchanged vs a trusted baseline).

| Result       | Action                                                  |
|--------------|---------------------------------------------------------|
| **Match**    | Continue validation; still check the file's structure   |
| **Mismatch** | Hold, reject or quarantine under policy; record why     |
| **Unknown**  | Inspect further; do **not** label it malicious or valid |

A matching signature is **not** proof of safety.

### Windows events ★★★

| Item                      | Meaning                                                                                                          |
|---------------------------|------------------------------------------------------------------------------------------------------------------|
| **4624 / 4625**           | Logon succeeded / failed                                                                                         |
| **Logon type 2 / 3 / 10** | Local (keyboard) / network / remote desktop                                                                      |
| **4625 sub status**       | `0xC000006A` wrong password · `0xC0000064` name does not exist · `0xC0000234` locked out · `0xC0000072` disabled |
| **4688**                  | Process creation (only if auditing is on; command line is a separate setting)                                    |
| **Run keys**              | Start programs at sign-in; persistence technique **MITRE ATT&CK T1547.001**                                      |
| **USBSTOR**               | A USB storage device was seen, **not** that a file was copied                                                    |

**No audit, no evidence:** if logon auditing is off (`auditpol`), the event is never written and no tool can find it.

### Timelines and application logs ★★

- **Normalise to UTC before sorting.** Keep the original time and offset too: 08:40 +01:00 = **07:40 UTC**.
- A good log entry: clear time, action, outcome, resource, request ID. **Never** passwords or tokens.
- A **missing** entry does not prove nothing happened (audit settings, retention, permissions).

---

## 6. NTFS security analysis

💡 *NTFS is the default Windows file system. Its metadata records which files exist and how they changed.*

### Structures ★★

![NTFS layers, VCN-to-LCN mapping and file slack](diagrams/ntfs-layout.svg)

| Term                       | Meaning                                                                |
|----------------------------|------------------------------------------------------------------------|
| **Cluster**                | Smallest unit of space allocated (e.g. 4,096 bytes)                    |
| **MFT record**             | One per file (usually 1,024 bytes). `4128:7` = record 4128, sequence 7 |
| **Resident / nonresident** | Data inside the record / in clusters located by **data runs**          |
| **VCN / LCN**              | Position in the file / position on the volume                          |
| **Slack**                  | Allocated space after the file's end                                   |
| **Attributes**             | `0x10` $STANDARD_INFORMATION · `0x30` $FILE_NAME · `0x80` $DATA        |

The **sequence number** increases when a record is reused, so `4128:7` and `4128:8` are different files.

### Cluster calculations ★★★

**Given:** a 9,400-byte file, 4,096-byte clusters, runs (start 120, length 2) and (start 900, length 1).

| Find                     | Working                            | Answer                  |
|--------------------------|------------------------------------|-------------------------|
| Clusters needed          | 9,400 ÷ 4,096 = 2.29, round **up** | **3**                   |
| Space allocated          | 3 × 4,096                          | **12,288 bytes**        |
| Slack                    | 12,288 − 9,400                     | **2,888 bytes**         |
| Read order               | Follow the runs                    | **120 → 121 → 900**     |
| Where is byte 8,500?     | 8,500 − (2 × 4,096) = 308          | **LCN 900, offset 308** |
| Its offset in the volume | (900 × 4,096) + 308                | **3,686,708**           |

For a whole-disk image, also add the volume's starting offset.

### FAT32, exFAT and NTFS ★★

| Feature                | FAT32                                       | exFAT                      | NTFS                         |
|------------------------|---------------------------------------------|----------------------------|------------------------------|
| Finds a file's data by | Cluster chain in the FAT (5 → 9 → 12 → END) | Bitmap, chains when needed | MFT attributes and data runs |
| Access-control lists   | No                                          | No                         | **Yes**                      |
| Alternate data streams | No                                          | No                         | **Yes**                      |
| Journals               | No                                          | No                         | **Yes**                      |

### Timestamps: SI vs FN ★★★

NTFS records four times: **created**, **modified** (content written), **MFT changed** (metadata changed) and **accessed** (may be delayed or switched off).

$STANDARD_INFORMATION (SI) holds the common timestamps, which software can set. $FILE_NAME (FN) holds a second set
stored with the name, which updates differently and may lag. **A mismatch → investigate** (copy, restore, application
behaviour or tampering). It does not prove tampering.

### Journals and deletion ★★

| Source          | Shows                                                                 | Limit                                           |
|-----------------|-----------------------------------------------------------------------|-------------------------------------------------|
| **$MFT**        | Records, names, allocation state                                      | Unused records may lose content                 |
| **$UsnJrnl:$J** | Which changes happened (rename = OLD_NAME + NEW_NAME, same reference) | **Not who or which process**; limited retention |
| **$LogFile**    | File-system consistency and recovery                                  | Not a history of user actions                   |

**Correlating records: a worked example** (all times UTC)

| Time     | Source          | Record                                                           |
|----------|-----------------|------------------------------------------------------------------|
| 09:14:02 | Application log | `export.complete`, `report.csv`, account `report-service`        |
| 09:16:00 | USN 984320      | `4128:7` RENAME_OLD_NAME `report.csv`                            |
| 09:16:00 | USN 984416      | `4128:7` RENAME_NEW_NAME `cache.tmp`                             |

- **Shows:** the same file (same reference `4128:7`, on the same volume) was renamed about two minutes after the export.
  Equal times are ordered by USN.
- **Does not show:** who renamed it, why, or that its content changed. A service account is not a person.
- **Check next:** job details, cleanup settings, and process records (4688) around 09:16.

**Deletion** only flips the record's in-use flag, removes the directory entry and frees the clusters in $Bitmap; the
bytes are not wiped.

![What survives an NTFS deletion](diagrams/deletion-recovery.svg)

Deletion guarantees neither recovery nor erasure; cluster reuse, TRIM and encryption reduce what is left. FAT32 marks a
deleted entry with **0xE5** and can release the cluster chain, so the order of the fragments may be lost.

| Recovery result      | What you get                                                   |
|----------------------|----------------------------------------------------------------|
| **Record + content** | The file can be rebuilt; validate its structure and length     |
| **Record only**      | Name, size or times show it existed, but the bytes are gone    |
| **Fragments only**   | **Carving** finds pieces; the name, path and times may be lost |

---

## 7. Information disclosure and safe failure

💡 *Disclosure: an application reveals data to someone who shouldn't have it. Safe failure: when something breaks, reveal
nothing and allow nothing.*

Five leak routes: **Responses, Errors, Login, Source, Logs.** 🧠 **"Real Engineers Log Secrets Loosely."**

### Response properties ★★★

```text
JSON sent:  displayName  course │ email  studentNumber  accountStatus  recoveryToken
Page shows: displayName  course │ (not shown, but the client still received them)
```

![The four stages of the outgoing response path](diagrams/response-path.svg)

The client receives **everything** sent. Build a **response contract (allowlist)** of fields: does the client **Need**
it, which **Audience**, what **Permission**? Object level = "may you see this record?"; property level = "which
fields?" (BOPLA, OWASP API3).

Data also leaks through **metadata** (internal IDs, versions), **headers and downloads**, and **caches** that keep old
responses.

**Disclosure vs output encoding:** disclosure means the recipient should not have the data (fix: send less). Output
encoding stops untrusted text running as script (fix: encode for the context). A response can pass one test and fail the
other.

### Safe errors ★★

![A failure gives the user a reference and the team the detail](diagrams/safe-errors.svg)

An error page is part of the interface (**CWE-209**: sensitive detail in an error message).

| Too much detail | What it reveals                              |
|-----------------|----------------------------------------------|
| Stack trace     | File paths, framework, code structure        |
| Database error  | Table names, query structure, pieces of data |
| Debug page      | Configuration values, environment details    |

- **User sees:** "We could not complete that request. Reference: R7Q2."
- **Team log has:** the event, time, technical context and the same reference, with no passwords or tokens.
- The fix limits what the error reveals; the underlying bug still has to be repaired.

### Username enumeration ★★★

💡 *Working out which accounts exist from how the login page responds.*

Different messages leak it (**CWE-204**): "Password is incorrect" means the account exists; "No account with that
address" means it does not. The list then feeds phishing and password attacks.

Even with one shared message, **timing** can leak it. A real user triggers the slow password hash; an unknown user is
rejected at once:

![Response time reveals real usernames](diagrams/timing-enumeration.svg)

**Fix:** the same message and status for both, comparable work for both (run a password hash even when the user is
unknown), attempt limits and monitoring. One slow response proves nothing; a repeatable gap does.

### Secrets and Git ★★★

- Keep keys out of source; use server configuration or a secret store; **stop if a key is missing** (no fallback value).
- **Git keeps history:** a key deleted in a later commit is still in the earlier one and **still works**. `.gitignore`
  only affects untracked files. An exposed `.git` folder reveals source and history.
- **Leaked secret, in order.** 🧠 **"Can Robbers Inspect Code?"**

![Contain, revoke or rotate, investigate, clean](diagrams/leaked-secret.svg)

1. **Contain:** restrict access to the exposed files.
2. **Revoke or rotate:** make the old value stop working.
3. **Investigate:** check how the key was used; preserve the evidence.
4. **Clean:** remove it from history and copies.

Revoke comes before clean because cleaning cannot recall copies already taken.

### Logging and failing closed ★★

Log selected fields (event, user, result, time), never passwords, tokens or whole forms. Record failed sign-ins, refused
access and permission changes, and restrict who can read the log.

| Result of the permission check | Action                          |
|--------------------------------|---------------------------------|
| Allowed                        | Export the records              |
| Not allowed                    | Refuse                          |
| Checking service unavailable   | **Refuse for now: fail closed** |

**Failing open** (allowing access when the check breaks) lets an attacker gain access by causing an outage.

---

## 8. Malware and ransomware

💡 *Malware is software made to harm or misuse a system, its data or users. Ransomware blocks access and demands
payment.*

### Categories ★★★

| Question            | Type                                                       |
|---------------------|------------------------------------------------------------|
| How it **spreads**  | **virus** (needs a host) · **worm** (spreads alone)        |
| How it **presents** | **Trojan** (looks legitimate)                              |
| What it **does**    | **backdoor** (gives access) · **rootkit** (hides activity) |
| What it's **for**   | **ransomware** (blocks access, demands payment)            |

**Ransomware-as-a-Service (RaaS):** developers rent the malware to affiliates, who buy footholds from **initial access
brokers**, then steal data, disable backups and encrypt. Labels overlap (a Trojan can deliver ransomware).

- **Replication is not the payload:** how malware spreads does not tell you what damage it does.
- **Polymorphic:** the code's appearance changes, often through new encryption and a new decoder. **Metamorphic:** the
  code itself is rewritten but behaves the same.
- One exact hash identifies only one version, so variants need behavioural detection.

### Delivery and social engineering ★★

Macros, document-reader exploits and links; impersonation and fake login pages. Verify through a **channel you already
know**, never one given in the message.

### Detection ★★★

| Method               | How                                               | Limit                              |
|----------------------|---------------------------------------------------|------------------------------------|
| **Signature / hash** | Matches known samples                             | Misses new variants                |
| **Heuristic**        | Rules about suspicious traits                     | False alarms                       |
| **Behavioural**      | Watches actions (mass file rewrites, persistence) | Context matters (backup software)  |
| **Static analysis**  | Inspect without running                           | Packing hides content              |
| **Dynamic analysis** | Run in a sandbox                                  | Quiet ≠ harmless; malware may wait |

A **digital signature** shows who signed it and that it is unchanged, **not** that it is harmless.

### Ransomware, backups and recovery ★★★

| Attack action      | Property harmed     | Does a backup help?                           |
|--------------------|---------------------|-----------------------------------------------|
| Encrypt live data  | **Availability**    | Yes: restore it                               |
| Copy or steal data | **Confidentiality** | **No**: a backup does not undo theft          |
| Alter records      | **Integrity**       | Only if you can tell which version is correct |

- **Double extortion:** encrypt the data *and* threaten to publish a stolen copy.
- Only a **restore test** proves a backup works; a sync copy can copy the damage, so keep versions.
- **A useful backup** is accessible, recent enough and protected from unwanted changes (offline or versioned).
- Paying, deleting the malicious file or renaming extensions back does **not** remove the attacker or decrypt data.
- **Forensics:** link the file to processes, accounts, network destinations and persistence.

**Evidence of data theft.** Encryption does not prove theft, and a ransom note is only a claim. Look for:

| Look for                                                       | Innocent explanation to rule out    |
|----------------------------------------------------------------|-------------------------------------|
| Large or unusual **outbound** transfers (firewall, proxy, DNS) | Scheduled backup or cloud sync      |
| Many files read by one account in a short time                 | Search indexing, antivirus, reports |
| Large archives (ZIP, RAR) created just before the transfer     | Normal packaging by staff           |
| File-transfer tools or new cloud destinations                  | Approved IT tools                   |

The case is stronger when these line up in UTC: files read → archive created → data sent. Bytes sent show **volume**,
not which files left. No record is not proof of no theft: logging may have been off or expired.

**Recovery order:** contain (isolate hosts) → find the entry route → remove persistence, reset credentials and end
sessions → restore from a clean, tested backup → monitor. Restoring before closing the entry route invites a second
attack.

**Testing recovery:** restore to an **isolated** system → check the hashes or record counts → start the **whole
service** (data, configuration and supporting systems) → sign in and complete a real task → record how long it took and
how old the data was → fix any gaps and repeat. "Backup job succeeded" shows only that a copy was made.

| Control                                       | Purpose                            |
|-----------------------------------------------|------------------------------------|
| Patching, reduced exposure                    | Remove known ways in               |
| Restricted execution, least privilege         | Limit what code can run and change |
| Network segmentation, separate admin accounts | Limit spread between systems       |
| Monitoring with a responder                   | Notice and act                     |
| Protected, tested backups                     | Recover service                    |

---

## 9. Authentication and password storage

💡 **Authentication** proves who you are. **Authorisation** decides what you may do. Password storage makes a stolen
password table as useless as possible.

### Three separate checks ★★★

Login → **authentication** · next request → **session validation** · results page → **authorisation**. A correct
password does not grant access to every record. An IP address is not an identity.

### Storing passwords ★★★

**The threat:** someone copies the account table and guesses passwords **offline**, on their own machine, where login
limits do not apply.

| What the table holds           | If it is stolen                                     |
|--------------------------------|-----------------------------------------------------|
| Plain password                 | Readable at once                                    |
| Encrypted password             | Recoverable by anyone who gets the key              |
| Fast hash (SHA-256, SHA-1)     | Billions of guesses per second are possible         |
| **Salted, slow password hash** | Each guess is expensive; the original is not stored |

| Operation            | What it does                            | Use                          |
|----------------------|-----------------------------------------|------------------------------|
| **Encryption**       | Two-way; a key recovers the original    | Data you must read later     |
| **Hashing**          | One-way fingerprint; no decryption step | Checking a file is unchanged |
| **Password hashing** | Salted, **deliberately slow**           | Checking a password          |

**HTTPS** protects the password in transit; **password hashing** protects the stored copy. You need both.

### Salt ★★★

💡 *A random value the library creates for each new password record. It is stored with the hash and is not secret.*

| Account | Password | Salt     | Stored hash        |
|---------|----------|----------|--------------------|
| A       | blue     | random A | hash A             |
| B       | blue     | random B | hash B (different) |

- **It does:** hide that two users share a password, defeat precomputed (rainbow) tables, and force the attacker to
  guess each account separately.
- **It does not:** make `blue` a strong password, or make a fast hash slow. The **cost** comes from the algorithm.
- One site-wide salt is not enough: equal passwords would still give equal hashes.

**Adobe 2013:** passwords were encrypted, not hashed, so equal passwords gave equal stored values: **3,011 accounts**
shared one value, and finding that password once reveals it for all of them. Readable hints (such as "color") made
guessing easier. **Lesson:** salted, costly hashing, and a secure reset flow instead of hints.

### Argon2id: what it is and why ★★★

💡 *A password-hashing algorithm that is deliberately slow and **memory-hard**: every guess must fill and revisit a large
block of memory.*

|                          | SHA-256                        | Argon2id                        |
|--------------------------|--------------------------------|---------------------------------|
| **Designed for**         | Processing data quickly        | Password hashing                |
| **Good for**             | File integrity                 | Storing passwords               |
| **Cost of one guess**    | Tiny                           | Adjustable: memory, time, lanes |
| **Many guesses at once** | Cheap on graphics cards (GPUs) | Each one needs its own memory   |

**Why memory matters:** a GPU can run thousands of fast hashes in parallel. At 64 MiB per guess, 1,000 guesses at once
need about 62.5 GiB, so running out of memory limits the attacker. Adding a salt to SHA-256 does **not** add this cost.

**What "id" means:** it combines two ways of choosing which memory blocks to read.

| Variant      | Memory access                             | Strength                                              |
|--------------|-------------------------------------------|-------------------------------------------------------|
| **Argon2i**  | **I**ndependent of the password           | Resists side-channel attacks (timing and cache clues) |
| **Argon2d**  | **D**ependent on the data being processed | Resists attacks that try to use less memory           |
| **Argon2id** | i-style first, then d-style for the rest  | **Balances both**                                     |

### Argon2id: the three settings ★★★

| Setting | Meaning                                   | Lecture example        | Lab (OWASP minimum)    |
|---------|-------------------------------------------|------------------------|------------------------|
| **m**   | **Total** working memory per hash, in KiB | 65536 KiB = **64 MiB** | 19456 KiB = **19 MiB** |
| **t**   | Passes (times it goes over that memory)   | **3**                  | **2**                  |
| **p**   | Parallel lanes the memory is divided into | **4**                  | **1**                  |

🧠 **"Memory, Time, Parallel."** The lab also uses a 16-byte random salt and a 32-byte hash.

**Memory calculation:**

| Find                 | Working                          | Answer                            |
|----------------------|----------------------------------|-----------------------------------|
| Memory for one check | 65,536 KiB ÷ 1,024               | **64 MiB** in total, not per lane |
| Memory per lane      | 64 MiB ÷ 4 lanes                 | **16 MiB**                        |
| 20 logins at once    | 20 × 64 MiB = 1,280 MiB; ÷ 1,024 | **1.25 GiB**                      |

**The trade-off:** the server pays this cost too. If the settings are too low, guessing is cheap; too high, and a burst
of logins can exhaust memory (an **availability** risk). So **benchmark** on the real server and **limit how many checks
run at once**.

### Argon2id: saving and checking a password ★★★

![Saving and verifying a password with Argon2id](diagrams/password-storage.svg)

| Step  | Saving (registration)                                                         | Checking (login)                                                  |
|-------|-------------------------------------------------------------------------------|-------------------------------------------------------------------|
| **1** | The password arrives over HTTPS                                               | The submitted password arrives over HTTPS                         |
| **2** | The library creates a **new random salt**                                     | Load the account's **stored** salt, settings and hash             |
| **3** | Argon2id computes the hash using m, t, p                                      | Run Argon2id on the attempt with the **stored** salt and settings |
| **4** | Store the algorithm, version, settings, salt and hash, **never the password** | Compare the two hashes: equal means the password is correct       |

**Nothing is decrypted.** A new salt at login would give a different hash, so even the right password would fail. Use
the library's `verify()` function; it handles the salt, the settings and a safe comparison.

### Argon2id: reading the stored record ★★★

```text
$argon2id$v=19$m=65536,t=3,p=4$<salt>$<hash>
```

| Part              | Meaning                                        |
|-------------------|------------------------------------------------|
| `argon2id`        | Algorithm variant                              |
| `v=19`            | Argon2 version (19 = hex 0x13), **not** a year |
| `m=65536,t=3,p=4` | Cost settings used for **this** record         |
| `<salt>`          | Random salt, Base64 text                       |
| `<hash>`          | Expected output, Base64 text                   |

Base64 is an **encoding**, not encryption. Because each record carries its own settings, you can raise the costs later:
old records still verify, and you re-hash each password at that user's next successful login.

### Argon2id: limits ★★★

- **Weak passwords can still be guessed.** Argon2id slows guessing; it does not stop it. Add a strong password policy,
  MFA and attempt limits.
- It protects the **stored copy** only. It does not stop phishing, credential stuffing, stolen sessions or SQL
  injection.
- It supports **authentication** (who you are), not **authorisation** (what you may do), which is a separate check.

**The whole idea in one paragraph:** *Argon2id is a salted, memory-hard password-hashing algorithm. If the database is
stolen, the attacker must guess passwords offline, and each guess costs significant memory and time, set by m, t and p.
A random salt per password makes equal passwords look different and defeats precomputed tables. At login, the server
repeats the calculation with the stored salt and settings and compares the results; nothing is decrypted. SHA-256 is
unsuitable because it is fast. Argon2id raises the cost of guessing but cannot save a predictable password, and the
server must be tuned to afford the same cost.*

---

## 10. Sessions, cookies and access control

💡 *A session lets the server recognise a signed-in user on later requests. Access control decides what that user may
do.*

### From password to session ★★★

![Sequence from password to session cookie](diagrams/session-sequence.svg)

1. **Sign in:** the browser sends the credentials over HTTPS.
2. **Create:** the server verifies the password and creates a session with a long random ID.
3. **Store:** `Set-Cookie` gives the browser that ID. It contains no password or role.
4. **Reuse:** each later request carries the ID. The server looks it up, checks it is valid, then checks **permission**.

The session ID is a **credential**: keep it out of URLs and logs, issue a new one at login (so an ID planted before
login is useless), and give it an expiry time.

**Logout must revoke the session on the server.** Deleting only the browser's cookie leaves the ID valid, so a stolen
copy still works. After revocation the old ID gets `401`.

### Cookie attributes ★★★

```text
Set-Cookie: __Host-session=<id>; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=1800
```

| Attribute            | Effect                                                                               |
|----------------------|--------------------------------------------------------------------------------------|
| **Secure**           | Sent only over HTTPS                                                                 |
| **HttpOnly**         | JavaScript can't read it; **does not stop XSS**                                      |
| **SameSite**         | Whether the cookie goes with requests from other sites (below)                       |
| **`__Host-` prefix** | Requires Secure, Path=/ and no Domain                                                |
| **Max-Age=1800**     | The browser keeps it for 1,800 s = 30 minutes; the server still needs its own expiry |

| Request arrives from…                   | Strict | Lax  | None; Secure |
|-----------------------------------------|--------|------|--------------|
| Your own site                           | sent   | sent | sent         |
| Another site: user clicks a normal link | –      | sent | sent         |
| Another site: hidden form POST          | –      | –    | sent*        |
| Your site inside another site's iframe  | –      | –    | sent*        |

\* unless the browser blocks third-party cookies

- **Lax** suits a normal shop: users arriving from links stay signed in, while cross-site form posts lose the cookie.
- **Strict** gives tighter isolation (e.g. an admin console), but users arriving from a link appear signed out.
- **None; Secure** is only for a service that really must work across sites.

**Site vs origin:** origin = scheme + host + port; site = scheme + registrable domain. `shop.cedar.example` and
`help.cedar.example` are same-site, different origins.

### Cross-site request forgery (CSRF) ★★★

💡 *Another site makes the victim's browser send a request the victim did not intend.*

![Cross-site request forgery flow](diagrams/csrf-flow.svg)

**Why it works:** the browser attaches the session cookie automatically, so the server sees a genuine, authorised user.
The role check confirms *who* sent it, not that they *meant* to.

**Defences:** a validated **CSRF token** (a secret value the other site cannot read), origin checks, and no state change
on GET. SameSite is an extra layer.

**How the token works:** the server creates a random token tied to the session → puts it in its own form → the browser
sends it back with the request → the server compares it and refuses if it is missing or wrong. The other site can make
the browser send the *cookie*, but it cannot read the *token*. XSS can, because that script runs inside your site.

|                  | XSS                                         | CSRF                                      |
|------------------|---------------------------------------------|-------------------------------------------|
| **What happens** | Attacker's script runs **inside** your site | **Another** site sends a request to yours |
| **Abuses**       | The user's trust in the site                | The site's trust in the browser           |
| **Main fix**     | Output encoding                             | CSRF token, SameSite                      |

### Access control ★★★

💡 *The server's decision about who may do what to which resource, checked on every request.*

![Vertical, horizontal and property access-control failures](diagrams/access-control.svg)

| Failure                                    | Question missed                           | Example                                                | OWASP API |
|--------------------------------------------|-------------------------------------------|--------------------------------------------------------|-----------|
| **Horizontal** (object level, BOLA / IDOR) | May this user access **this record**?     | Lina changes order 7201 to 7202 and reads Omar's order | API1      |
| **Property level** (BOPLA)                 | Which **fields** may they read or change? | The right order, but a hidden field is returned        | API3      |
| **Vertical** (function level, BFLA)        | May this role do **this action**?         | Lina calls the refund API directly                     | API5      |

**Start with an explicit policy** (Lina owns 7201, Omar owns 7202):

| Requester        | Read 7201 | Read 7202 | Issue a refund |
|------------------|-----------|-----------|----------------|
| Lina             | Allow     | Deny      | Deny           |
| Omar             | Deny      | Allow     | Deny           |
| Support staff    | Allow     | Allow     | Allow          |
| No valid session | Deny      | Deny      | Deny           |

Owning a record does not give permission for every action on it: reading and refunding are separate checks.

- An ID says **which** object, not **who** may access it. Correct check: `account.id === order.ownerId` **OR**
  `role === "support"`, from trusted server-side data.
- Check **every route**, including exports and downloads, and check **before** changing anything.
- Hidden buttons and random IDs are **not** access control. Random IDs still leak through history, Referer headers,
  emails and logs.
- Status codes: **401** no valid session · **403** authenticated but refused · **409** conflict (e.g. a second refund).
- **First American, 2019:** changing a document number exposed over 800 million images.

**The checks in order** (pseudocode for a refund):

```text
POST /orders/{id}/refund
  session = find valid session          none          → 401
  CSRF token matches the session?       no            → 403
  session.role == "support"?            no            → 403, log access_denied
  order = find order by id (bound)      none          → 404
  order already refunded?               yes           → 409
  save refund + audit record in one transaction
  return only { orderId, status }                     → 200
any unexpected error                    → roll back, log the detail, return 500 + a reference
```

Every path that is not clearly allowed ends in a refusal: this is **failing closed**.

---

## 11. SQL injection

💡 *A failure to keep data separate from database instructions: input changes the structure of the SQL query (CWE-89).*

### How it works ★★★

```sql
-- built by joining text: the input  ' OR 1=1 --  becomes part of the SQL
SELECT id, surname
FROM employees
WHERE department_id = 10 AND surname LIKE '%'
   OR 1 = 1 -- %'
```

🧠 **"Quote, OR, Comment":** the quote ends the string, `OR 1=1` is always true, `--` comments out the rest. AND binds
before OR, so the department filter is bypassed. The same trick on a login (`admin' -- `) removes the password check.

```text
department = 10 AND surname LIKE '%'   OR   1=1
└──── the developer's filter ────┘     OR   always true   →   every row returned
```

| Form             | How it works                                                                   |
|------------------|--------------------------------------------------------------------------------|
| **Visible**      | Extra rows appear; `UNION` adds another query's results                        |
| **Blind**        | No data shown; the attacker infers it from different content or response times |
| **Second-order** | A stored value is later used unsafely in another query                         |

**Impact:** data read without permission (C), records changed (I), login bypassed, data deleted (A). It depends on what
the database account may do.

### The fix ★★★

```javascript
const stmt = db.prepare("SELECT id, surname FROM employees WHERE department_id = ? AND surname LIKE ?");
const rows = stmt.all(userDepartment, "%" + term + "%");   // values bound separately, treated as data
```

**Why binding works:** the database receives a fixed query and the values separately. The structure is already decided,
so `' OR 1=1 --` is only text to search for.

- **Bind every value** through the driver. Calling `prepare()` after inserting input does not help.
- **Map structural choices** (sort column, ASC/DESC) to a fixed allowlist; placeholders cannot stand in for identifiers.
- **Check every query path:** ORM raw queries, custom filters, reports.
- **Supporting layers:** least-privilege database account (read-only for reporting), concise errors with a correlation
  ID, patching. A WAF or banning apostrophes is not the fix.
- **Binding is not authorisation:** results must still stay within the user's permitted records.
- **Test:** a real name like O'Connor works; an unsupported sort is rejected; the attack string is treated as text.
- **Incidents:** TalkTalk 2015 (156,959 customers, £400,000 fine) · MOVEit 2023 (CVE-2023-34362, CL0P).

---

## 12. OS command injection

💡 *Untrusted input reaches a command interpreter (shell), so extra operating-system commands run with the server's
privileges (CWE-78).*

![Shell string versus argument list](diagrams/command-injection.svg)

```text
host = "8.8.8.8; id"

UNSAFE  subprocess.run("ping -c 2 " + host, shell=True)
        → the shell runs ping, then runs id
SAFE    subprocess.run(["ping", "-c", "2", "--", host], shell=False)
        → one argument, which ping rejects as an invalid host name
```

**Why it works:** the **shell** reads the whole string and treats `;` as the start of a new command. With an argument
list there is no shell, so the value stays one argument.

**Impact:** read private files (C), change the site's content (I), stop the service (A), all with the server account's
privileges.

Shell operators: `;` (run next anyway) · `&&` (run next if first succeeds) · `&` (background).

**The fix ★★★**

1. **Prefer a library** to a shell command (e.g. an image library instead of calling a converter).
2. If a process is needed, **fix the executable** and pass **arguments individually** with the shell disabled (
   `shell=False`).
3. **Keep `--` and validate the value** (e.g. as a hostname), so a value starting with `-` can't become an option 
   (**option injection**).
4. **Constrain the worker:** non-root, limited files, timeouts, size limits; a failed job is not marked complete. These
   reduce impact but do **not** fix the injection.
5. **Test:** a filename with spaces arrives as one argument; unsupported options are rejected; timeouts are handled.

Same principle as SQL injection: **keep data apart from instructions.**

### Safe file handling ★★★

💡 **Path traversal:** *input such as `../../etc/passwd` makes the server open a file outside the intended folder. No shell
is needed, so removing the shell does not fix it.*

```text
UNSAFE  open("/srv/reports/" + name)
SAFE    name = allowed[reportId]                    not in the list      → refuse
        path = resolve("/srv/reports/" + name)      outside /srv/reports → refuse
        check this user may read this report        no                   → refuse
        open(path)
```

**Uploads:** limit the size, allow only the types you need and check the content as well as the extension, give the file
a **server-generated name**, and store it outside the web folder where it cannot run.

**Test for failure:** try `../`, an absolute path, an oversized file, a wrong type and a timeout. Each must be refused
cleanly, leave no half-finished file, and be logged.

---

## 13. Ethical hacking and the penetration test

💡 *A penetration test is a commissioned, authorised assessment that tries to find and prove weaknesses so they can be
fixed.*

![Agree, test, report, retest](diagrams/pentest-lifecycle.svg)

- **Authorisation:** written; names the system owner, objectives and the people allowed to test. Testing without
  permission is an offence (Ireland: Criminal Justice (Offences Relating to Information Systems) Act 2017).
- **Scope:** assets, time window, permitted methods, exclusions, contacts, who can pause the test.
- **Evidence:** a scanner alert is a **lead**, not a finding. Record what was confirmed and what is uncertain. Capture
  enough to show impact, no more personal data than needed. Note the UTC time, tester and steps, hash and encrypt the
  files, limit who can open them, and delete them on the agreed date.
- **Stop conditions:** if you reach data or systems outside the scope, stop, keep minimal evidence and tell the agreed
  contact.
- **Report:** each finding states the affected asset, the observed condition, the evidence, the likely impact and the
  recommended fix; prioritise by asset importance, reachability and data at risk.
- **Retest:** agree an owner and date for each fix, repeat the test, and record what is resolved and what is still open.

**Example finding**

| Part          | Example                                                                                      |
|---------------|----------------------------------------------------------------------------------------------|
| **Asset**     | Orders API, `GET /api/orders/{id}`                                                           |
| **Condition** | No ownership check on the server                                                             |
| **Evidence**  | Test user Lina requested 7202 and received Omar's order (personal data hidden in the report) |
| **Impact**    | Any customer can read other customers' orders                                                |
| **Fix**       | Check owner or support role on every route; retest with two accounts                         |

---

## 14. Malware artefacts and indicators of compromise

💡 *An artefact is a trace you can examine. An indicator of compromise (IoC) is a trace or pattern used to look for a
suspected compromise. Its value depends on context and corroboration.*

| Source      | Examples                                                             | Caution                                                |
|-------------|----------------------------------------------------------------------|--------------------------------------------------------|
| **Files**   | Hashes, paths, filenames, signer                                     | A hash identifies one exact file only                  |
| **Host**    | Process creation, services, scheduled tasks (execution, persistence) | Record host, user and time                             |
| **Network** | DNS lookups, connections                                             | Shared infrastructure and normal services look similar |

![Indicators are stronger together on one timeline](diagrams/ioc-chain.svg)

- **Correlate on a timeline** before deciding; one filename alone means little.
- Record **provenance and confidence** (source, collection time, reasons).
- Consider **legitimate explanations** (approved software, expected behaviour).
- Search telemetry across hosts, validate each alert in context, and **reassess stale** domains and IP addresses.

---

## 15. Writing YARA rules

💡 *YARA matches patterns in files or memory. A rule states which evidence to look for and how to combine it. It reads
bytes; it never runs the file.*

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

| Kind      | Example                                                     | Use                                            |
|-----------|-------------------------------------------------------------|------------------------------------------------|
| **Text**  | `"TARN" nocase` · `"Global" wide`                           | Modifiers: `nocase`, `wide`, `fullword`, `xor` |
| **Hex**   | `{ DE ?? ?? 54 }` · `{ DE [2] 54 }` · `{ DE ( 01 \| 02 ) }` | Wildcard `??`, jump `[2]`, choice `( \| )`     |
| **Regex** | `/TARN-[0-9A-F]+/`                                          | A value with a known shape, e.g. a mutex name  |

Use the **strictest kind that still covers the family**: every wildcard lets more harmless files match.

### Conditions ★★★

| Condition                           | Means                                      |
|-------------------------------------|--------------------------------------------|
| `uint16(0) == 0x5A4D`               | File starts with **MZ**: a Windows program |
| `filesize < 200KB`                  | Small files only                           |
| `$a at 0` · `$a in (0..1024)`       | At an exact place, or inside a range       |
| `#a >= 3`                           | The string appears 3 or more times         |
| `2 of ($a, $b, $c)` · `any of them` | Counts and sets                            |
| `$a and not $b`                     | Combine with and, or, not                  |

"TARN" anywhere is a **weak** claim; "TARN" inside a small Windows program is a **strong** one. A lazy condition (
`any of them`) is how a rule ends up matching a text report.

### Modules: describe structure and behaviour ★★

```text
import "pe"                                   import "math"
pe.imports("kernel32.dll","WriteProcessMemory")    pe.number_of_imports < 3
pe.imports("kernel32.dll","CreateRemoteThread")    section entropy > 7.5   (near 8 = packed)
pe.imports("wininet.dll","InternetOpenA")
```

- **Imports last longer** than strings: renaming a mutex is one line of code; dropping the ability to write into another
  process means rewriting the program. Require **all three**: a debugger legitimately uses the first two.
- **Packed samples** hide their strings, so describe the shape instead: few imports and a high-entropy section. A
  harmless compressed program looks similar, so add a distinguishing trait.

### Tuning, speed and lifespan ★★★

![The YARA tuning loop](diagrams/yara-tuning.svg)

- **False positive** = a harmless file matched. **False negative** = a harmful file missed. Tuning decides which mistake
  costs more where the rule runs.
- Keep a **goodware set** (normal programs, installers, documents from where the rule will run).
- **Speed:** cheap checks first (size, first two bytes); avoid very short strings; regex last and anchored; test on a
  large folder.
- **Lifespan:** shared family traits, not one sample's quirks; family, date and reference in `meta`; small named rules
  combined (`rule Family { condition: Marker or Imports or Packed }`).
- *A rule that fits one sample exactly is a slow way of writing its hash.*

### What a match means ★★★

| A match means                                                                        | A match does NOT mean                   |
|--------------------------------------------------------------------------------------|-----------------------------------------|
| The file has the traits described; worth a closer look; may belong to a known family | The file is malicious; the file has run |

**A miss does not mean the file is safe.** Check origin, signer and host activity before deciding.

---

## 16. Automating security tasks

💡 *Using scripts and rules to process security data at scale, with a person kept for uncertain or high-impact
decisions.*

### What to automate ★★★

| Automate                                           | Keep a person involved                 |
|----------------------------------------------------|----------------------------------------|
| Collecting and parsing the same logs daily         | Uncertain or high-impact cases         |
| Checks with a clear pass/fail and countable errors | Acting against a user on thin evidence |
| Decisions you can recover from                     | Anything hard to undo                  |

**Give every alert an owner.** Target (2013): alerts were reportedly raised but not acted on. *A detection that nobody
owns protects nobody.*

### Reading logon failures ★★★

4625 fields: target account, source address (context, not a person), logon type, sub status (`0xC000006A` bad password,
`0xC0000064` unknown account).

| Pattern                                            | Consistent with                |
|----------------------------------------------------|--------------------------------|
| One account, many failures, one source, short time | Password guessing              |
| Many accounts, few failures each, one source       | **Password spraying**          |
| Failures for names that don't exist                | Name guessing or typos         |
| A few failures, then success                       | A forgotten password           |
| Many people, one address                           | A busy office (shared address) |
| One failure every 30 minutes                       | A job with a stale password    |

**Where you count decides what you see** (per account, per source, over time). These patterns are consistent with a
cause, not proof.

### Building a detection ★★

![Building a detection in six steps](diagrams/detection-build.svg)

- **Every rule has two errors.** Measure both:

![True and false positives and negatives](diagrams/confusion-matrix.svg)

- **Regex example:** encoded PowerShell (`-e`, `-enc`, `-encodedcommand` + Base64 text) finds a *feature*, not malice.
  Context adds evidence (PowerShell started by Word or Excel).
- **4688 command lines** are empty unless auditing and the command-line policy are both on; they may contain passwords,
  so protect the log. Missing data = a collection gap.
- **A detection rule is code:** Cloudflare (2 July 2019) — one badly written regex exhausted CPU and caused a 27-minute
  outage. Test, limit and roll out in stages.
- **Sigma** is a shared format for log detection rules (log source, detection, condition, false positives, level).

### Logging and detection (Week 11 lab) ★★★

**Log the events an investigator needs:** failed **and successful** logins, access denied (with the reason: not signed
in, not staff), admin actions (price changes), password-reset requests. Each line answers **who, what, when, from where**; never a password or reset code.

![Trusting exactly one proxy versus trusting the whole header](diagrams/proxy-trust.svg)

**Improving a detector** (each step measured on known answers):

| Rule                                                                        | Result                                                             |
|-----------------------------------------------------------------------------|--------------------------------------------------------------------|
| ≥ 10 failures per source                                                    | Catches attackers, but flags the office and the stale-password job |
| + **time window** (rate, not total)                                         | Fewer false alarms; the office and job still flagged               |
| + **distinct accounts** (≥ 3 accounts = sprayer, or 2× threshold = guesser) | Every attacker caught, 0 false alarms                              |
| + **failures then a success**                                               | Shows **who got in**: the alert that matters most                  |

A detector is a **measurable rule**: count its misses and false alarms. A wrongly trusted input can aim your response at
an innocent source.

### Static analysis tools (Week 10 lab) ★★

| Tool                         | Good at                                             | Can't see                                  |
|------------------------------|-----------------------------------------------------|--------------------------------------------|
| **ESLint** (security plugin) | Risky calls such as `exec`, `eval`                  | Data flow into SQL or templates            |
| **Semgrep**                  | Project rules, e.g. request data reaching a DB call | Anything its rules don't describe          |
| **Gitleaks**                 | Keys and tokens in files and Git history            | Secrets that match no rule                 |
| **npm audit**                | Libraries with known flaws                          | Whether your code uses the flawed function |

No tool finds everything. Missing checks, missing headers and order ownership need **dynamic testing** (curl, ZAP) or a
reviewer. Treat each finding as a claim: **can outside data reach this line? Is it kept apart from the command? What
harm could follow?**

---

*Good luck in the exam.*
