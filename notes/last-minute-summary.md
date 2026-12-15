[← README](../README.md) · [Final review sheet →](13-final-review-sheet.md)

# Last-minute summary

Every item on the lecturer's exam topic list (sections 1–9), plus the later lecture chapters (sections 10–15), one line
each. Read it shortly before the exam. Each heading links to the full notes.

## The rules behind most answers

- **A clue is not proof.** Records show *what* happened, not who or why → "warrants investigation".
- **Proves / always / never / eliminates** usually makes an option false.
- **Hiding is not fixing.** A hidden button, field or error, or a deleted key, still leaves the capability there.
- **The server decides.** Browser checks are not enforced. **Fail closed:** refuse when unsure.
- **Incidents:** **contain and revoke first**, clean up later.

## 1. [Cybersecurity foundations](../README.md#1-cybersecurity-foundations)

- **CIA triad:** Confidentiality (who can see it?) · Integrity (can it be trusted?) · Availability (is it there when
  needed?). The goals can conflict.
- **Threat, vulnerability, impact, risk:** what could cause harm · the weakness · the resulting harm · **risk ≈
  likelihood × impact**, for comparing only, not an exact number.
- **Threat actors and motives:** cybercriminals (money) · state-linked groups (intelligence, patient) · insiders (
  trusted, may just be **mistaken**) · opportunists (scan widely). Motive is a **hypothesis**, not attribution.
- **Attack surface vs vector:** surface = **where** contact is possible (login form) · vector = **how** it's used (
  credential stuffing).
- **Layered defence:** **Prevent → Detect and respond → Recover**, because any single control can fail. HSE 2021:
  detected on 31 March but in **monitoring mode**, so nothing was stopped.
- **Zero trust:** principles, **not a product**. Network location earns no trust; authorise each access explicitly;
  least privilege; keep re-checking.

## 2. [Threat modelling](../README.md#2-threat-modelling)

- **Shostack's Four Questions:** What are we working on? · What can go wrong? · What will we do about it? · Did we do a
  good enough job? 🧠 **Work, Wrong, Do, Done** (a repeating cycle).
- **Simple system models:** actors, processes, data stores, external systems + data flows + **trust boundaries** (where
  trust level changes). Every finding → a **documented decision**.
- **STRIDE:** Spoofing→**Authentication** · Tampering→**Integrity** · Repudiation→**Accountability** · Information
  disclosure→**Confidentiality** · Denial of service→**Availability** · Elevation of privilege→**Authorisation**. Finds
  threat *types*, **doesn't rank them**.
- **Responses:** **Eliminate, Mitigate, Transfer, Accept**. Accept needs a reason and an owner.

## 3. [Data hiding](../README.md#3-data-hiding)

- **Steganography vs cryptography:** steganography hides that a message **exists**; cryptography hides **what it says**.
  Steganography alone gives no confidentiality. LSB: 44 + bit 1 → 45.
- **Detection (steganalysis):** layered checks: file properties, statistics, visual artefacts, context. Compare hashes
  with a known original if one exists; a normal-looking image isn't proven unchanged.
- **Entropy:** 0 bits (constant) · 1 bit (fair coin) · **8 bits** (max per byte). High entropy = compressed, encrypted,
  packed or random: a **clue, not a verdict**.
- **NTFS alternate data streams:** named streams hidden beside a file (`file:stream`). A normal hash covers the *
  *default stream only**. `Zone.Identifier` is legitimate, so an ADS isn't suspicious in itself.

## 4. [OWASP Top 10:2025](../README.md#4-owasp-top-10-2025)

🧠 **All My Students Can Improve During Autumn If Learning's Easy**

| A01–A05                                | A06–A10                                        |
|----------------------------------------|------------------------------------------------|
| **A01** Broken Access Control          | **A06** Insecure Design                        |
| **A02** Security Misconfiguration      | **A07** Authentication Failures                |
| **A03** Software Supply Chain Failures | **A08** Software or Data Integrity Failures    |
| **A04** Cryptographic Failures         | **A09** Security Logging and Alerting Failures |
| **A05** Injection                      | **A10** Mishandling of Exceptional Conditions  |

A07 = who are you? A01 = what may you access? · A03 = the whole supply chain, A08 = *this* artifact · A06 = the rule was
never designed · A10 = fails open on errors · Parameters protect the database, output encoding protects the browser.

## 5. [Cybersecurity signals](../README.md#5-security-signals-and-evidence)

- **File type checks:** extension (a claim) → signature/magic bytes (first bytes) → parser (whole structure) → SHA-256 (
  unchanged vs a baseline?). Mismatch → hold or quarantine and record why; **unknown ≠ malware**.
- **Timestamps:** keep the original **and** UTC. Subtract a positive offset: 08:40 +01:00 = **07:40 UTC**.
- **Application logs:** clear time, action, outcome, resource, request ID. **Never** passwords or tokens.
- **Windows events:** **4624** success · **4625** failed logon · type **2** interactive · **3** network · **4688**
  process creation (needs audit policy) · Run keys = persistence **T1547.001** · USBSTOR = device seen, **not** a file
  copied.
- **Building a timeline:** **normalise to UTC**, then sort. Observe → Interpret → Test against an independent source. A
  suspicious sequence **warrants investigation**, it isn't proof.

## 6. [NTFS security analysis](../README.md#6-ntfs-security-analysis)

- **File-system structures:** disk image → partition → volume → MFT record → attributes and streams. Cluster =
  allocation unit. **VCN = position in the file**, **LCN = on the volume**. Slack = allocated space after the file's
  end.
- **MFT:** one record per file (usually 1,024 bytes). `4128:7` = record 4128, sequence 7. Attributes `0x10` SI · `0x30`
  FN · `0x80` $DATA. Resident = data inside the record.
- **Timestamps:** **SI** (common set, easier to change) vs **FN** (stored with the filename). A mismatch → investigate (
  copy, restore, app or tampering), **not** proof.
- **Deletion and recovery:** guarantees **neither** recovery nor erasure; cluster reuse, TRIM and encryption reduce
  what's left. FAT32 deleted entry = **0xE5**.
- **Journals and change records:** **$UsnJrnl:$J** = which changes happened (rename = OLD_NAME + NEW_NAME, same
  reference), **not who or which process** · **$LogFile** = consistency and recovery, not user history.

## 7. [Information disclosure and safe failure](../README.md#7-information-disclosure-and-safe-failure)

- **Error handling:** user gets a generic message + reference (R7Q2); the detail goes to a restricted log. **Fail closed
  ** if permission can't be checked.
- **Response properties:** the client receives **everything** sent, not just what the page shows. Send an **allowlist**
  of fields (Need, Audience, Permission).
- **Username enumeration:** different messages reveal real accounts (CWE-204). Identical messages can still leak through
  **timing**.
- **Secrets in source code and Git:** use server config or a secret store; stop if a key is missing. Git keeps history
  and `.gitignore` doesn't touch it. Leak: **Contain → Revoke/rotate → Investigate → Clean**.
- **Logging:** record selected fields (event, user, result, time), never passwords or tokens. Leak routes: **Responses,
  Errors, Login, Source, Logs**.

## 8. [Malware and ransomware](../README.md#8-malware-and-ransomware)

- **Categories:** virus (needs a host) · worm (spreads alone) · Trojan (disguised) · backdoor (access) · rootkit (
  hides) · ransomware (extorts). Polymorphic = new wrapper, metamorphic = rewritten code.
- **Delivery and social engineering:** macros, reader exploits, links; impersonation and fake logins. Verify through a *
  *channel you already know**. Scareware only *claims* infection.
- **Detection methods:** signature/hash (known samples) · heuristic (suspicious traits) · behavioural (what it does) ·
  static (no run) vs dynamic (run it; quiet ≠ harmless). A digital signature = who signed it, **not harmless**.
- **Ransomware:** encrypting → **A** · stealing → **C** · altering → **I**. Double extortion. Paying or renaming
  extensions back fixes nothing.
- **Backups:** restore availability, **not** confidentiality. Only a **restore test** proves one works; a sync copy
  copies the damage.
- **Forensic evidence:** link the file to processes, accounts, network destinations and persistence. Deleting the file ≠
  removing the attacker; malware family ≠ attacker identity.

## 9. [Authentication and sessions](../README.md#9-authentication-and-password-storage)

- **Password storage:** **salted, deliberately slow password hash**, never plaintext or encryption. A salt makes equal
  passwords hash differently but adds **no cost**. SHA-256 is too fast. HTTPS protects transit; hashing protects
  storage.
- **Verification:** recompute with the **stored** salt and settings, then compare. **Nothing is decrypted.**
- **Argon2id:** m = memory, t = passes, p = lanes. Lecture **64 MiB, t=3, p=4** (RFC 9106) · lab **19 MiB, t=2, p=1** (
  OWASP min). `v=19` = **0x13**, not a year. Hybrid of Argon2i (side-channel resistant) and Argon2d (resists
  memory-saving attacks). m is the **total**: 64 MiB ÷ 4 lanes = 16 MiB each; 20 logins at once = **1.25 GiB**, so
  benchmark and limit concurrent checks. It slows guessing; a weak password can still be found.
- **Cookies:** Secure (HTTPS only) · **HttpOnly** (JS can't read it, **doesn't stop XSS**) · **SameSite** Strict / **Lax
  ** (top-level links only) / None (needs Secure) · `__Host-` = Secure + Path=/ + no Domain · Max-Age=1800 = 30 min.
- **Sessions:** an opaque random ID is a **credential**. Issue a new one at login; logout must **revoke it on the server
  **. Same-site ≠ same-origin.
- **Access control:** checked on the server, on every request. `id === ownerId` **OR** `role === "support"`. API1 wrong
  record (horizontal) · API3 wrong field · API5 wrong action (vertical). **401** no session · **403** refused · **409**
  conflict.

## 10. [SQL injection](../README.md#11-sql-injection)

- **What:** input changes the *structure* of a SQL query (CWE-89). 🧠 **Quote, OR, Comment:** `' OR 1=1 --` ends the
  string, adds an always-true condition, comments out the rest. `admin' -- ` skips the password check.
- **Forms:** visible (extra rows, `UNION`) · blind (content or timing differences) · second-order (stored value used
  later).
- **Fix:** **bind every value** through the driver; map sort columns and ASC/DESC to a fixed **allowlist**; check ORM
  raw queries, filters and reports. `prepare()` after inserting input doesn't help.
- **Supporting layers, not fixes:** least-privilege DB account, generic errors with a correlation ID, WAF. **Binding ≠
  authorisation:** results must stay within the user's records.

## 11. [OS command injection](../README.md#12-os-command-injection)

- **What:** input reaches a shell and extra commands run with the server's privileges (CWE-78). `;` run next anyway ·
  `&&` if the first succeeds · `&` background.
- **Fix:** prefer a library; otherwise a fixed executable with **arguments passed individually, no shell**; keep `--`
  and validate the value (blocks option injection).
- **Limit impact:** non-root worker, limited files, timeouts, size limits. These **reduce harm but don't fix** the
  injection.

## 12. [Ethical hacking and the penetration test](../README.md#13-ethical-hacking-and-the-penetration-test)

- **Process:** **Agree → Test → Report → Retest.**
- **Agree:** **written authorisation** (owner, objectives, named testers), scope, time window, methods, exclusions, *
  *stop conditions**, evidence-handling plan. Unauthorised testing is an offence (Criminal Justice Act 2017).
- **Test:** a scanner alert is a **lead**, not a finding; minimise personal data.
- **Report:** asset · condition · evidence · impact · fix, prioritised in context. Then agree owners and dates and *
  *retest**.

## 13. [Malware artefacts and IoCs](../README.md#14-malware-artefacts-and-indicators-of-compromise)

- **Artefact** = a trace you can examine. **IoC** = a trace or pattern used to hunt a suspected compromise; worth only
  as much as its **context and corroboration**.
- **Sources:** files (hashes, paths, signer) · host (process creation, services, scheduled tasks) · network (DNS,
  connections).
- **Method:** correlate on a **timeline**; record **provenance and confidence**; rule out legitimate explanations;
  reassess **stale** domains and IPs.

## 14. [YARA rules](../README.md#15-writing-yara-rules)

- **What:** pattern matching in files or memory. Parts: **meta** (purpose, provenance, date) · **strings** (text, byte
  patterns) · **condition** (how they combine).
- **Strings:** text (`nocase`, `wide`, `fullword`, `xor`) · hex (`??` wildcard, `[2]` jump, `( | )` choice) · regex (
  known shape). Use the strictest kind that still covers the family.
- **Conditions:** `uint16(0) == 0x5A4D` (MZ, Windows program) · `filesize <` · `2 of (...)` · `#a >= 3`. **pe** module:
  imports (behaviour lasts longer than strings) · **math** module: entropy > 7.5 = packed.
- **Good rule:** several **meaningful** features; generic headers and common library text are weak alone. A rule that
  fits one sample exactly is just a slow hash.
- **Test:** known positives **and** clean, similar files; track **false positives** and **misses** (packed samples).
- **Tuning loop:** write → run on bad (misses) → run on good (false alarms) → change one thing, re-run all.
- **A match = evidence for investigation**, not a verdict: not malicious, not "it ran". A miss is not "safe".

## 15. [Automating security tasks](../README.md#16-automating-security-tasks)

- **Automate** repeatable decisions whose errors you can measure; **keep a person** for uncertain, high-impact or
  irreversible steps. Every alert needs an **owner** (Target 2013).
- **Logon failures (4625):** one account, many failures = guessing · many accounts, few failures, one source = *
  *password spraying** · then a success = maybe a forgotten password · one failure every 30 min = stale password in a
  job. Sub status `0xC000006A` bad password, `0xC0000064` unknown account; logon type **10** = remote desktop.
- **Where you count decides what you see** (per account, per source, over time). Patterns are consistent with a cause,
  not proof.
- **Detection rules:** parse → count unparsed lines → group → test on normal **and** suspicious data. Two errors: *
  *false positives** and **false negatives**. A rule is code (Cloudflare 2019: one regex, 27-min outage).
- **Log the right events (Week 11):** login success *and* failure, access denied with reason, admin actions, reset
  requests; who, what, when, from where; never passwords. Behind a proxy, trust **exactly one** proxy's
  `X-Forwarded-For` (`trustProxy: 1`); trusting all lets attackers forge their address. Detector: time window (rate) +
  distinct accounts + failures-then-success.
- **Static tools (Week 10):** ESLint (risky calls) · Semgrep (custom rules) · Gitleaks (secrets incl. Git history) · npm
  audit (vulnerable libraries). None finds missing checks or ownership; that needs dynamic testing or a reviewer.

## If stuck on an answer

Say what the evidence **shows**, then what it **can't show**, then what you'd **check next**.

More detail: [Final review sheet](13-final-review-sheet.md) (all memory tricks, key numbers and confusable pairs).
