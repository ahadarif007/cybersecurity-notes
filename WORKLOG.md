# Work log: CSSP revision notes

A running record of changes to these notes, so work can resume from here.

## Repository layout

- `README.md`: main revision notes (core topics). Contains no practice questions.
- `notes/`: review sections (labs, calculations, final review sheet), practice MCQs, appendices, last-minute summary.
- `CSSP Complete Lecture Slides.pdf`: lecture slides (source material).
- `graphify-out/`: knowledge graph of the notes (gitignored). Refresh with `graphify update .`.

## History

### 2026-11-19: restructure for the MCQ exam

- Renamed `CSSP-exam-revision.md` to `README.md` (`git mv`, history kept).
- Moved sections 11–14 and appendices A–D into `notes/`, with navigation links.
- Tightened the README wording without removing facts (checked by script: every number, code snippet and key term kept).
- Added `notes/last-minute-summary.md`, organised by the lecturer's 9 exam topics.
- Added 20 text figures and 28 one-line definitions to the README.
- Not committed at the end of that session.

### 2026-12-13: rewrite for the written exam

Request: check the README, keep no sample questions or answers in it, add new course content from Moodle (course page and SCORM package), apply the 80/20 rule, and write easy, professional explanations for a written exam. Work on the existing README. Do not read the course project. No new sample questions.

Steps:

- [x] Read new sections on the Moodle course page
- [x] Read the SCORM packages (lecture notes, Automating Security Tasks, Week 10 lab)
- [x] Compare against the README and list gaps
- [x] Rewrite the README
- [x] Verify links; update this log

**Result:** `README.md` rewritten in place: 997 → 675 lines (59 → 34 KB). Sections: The 80/20 core (8 ideas) · How to write a strong answer ("What, Why, Example, Limit, Fix") · topics 1–10 trimmed to essentials · new 11 SQL injection · 12 OS command injection · 13 Ethical hacking and the penetration test · 14 Malware artefacts and IoCs · 15 Writing YARA rules · 16 Automating security tasks (incl. Week 10 static-analysis tools). Checks: all links and anchors resolve, no Q&A or MCQ links in the README, code fences balanced. Graph refreshed. Not committed.

**Open items / next steps:**
- ~~`notes/last-minute-summary.md` covers only the lecturer's original 9 topics.~~ Done 2026-12-13: added summary sections 10–15 (SQL injection, OS command injection, pen testing, IoCs, YARA, automating security tasks), linked to README §11–16. Summary numbering is offset by one from the README because summary §9 covers README §9 and §10.
- `notes/` page titles still carry their old numbers (11–14), which now overlap README section numbers.
- Not read: Week 11 logs lab, InsecureUpload, Galway Security Lab (zip downloads) and the Yara lab videos. If the exam covers insecure file upload in detail, read InsecureUpload next.
- The YARA example in README §15 is a general illustration, not the lab's rule.

Findings and decisions are recorded below as the work proceeds.

- Started `WORKLOG.md` (this file).
- Opened the course page in the built-in browser. Redirected to the Microsoft sign-in page (login.microsoftonline.com). Waiting for the user to sign in. Nothing on Moodle read yet.
- Switched to Claude in Chrome at the user's request (already signed in to Moodle there).
- **Final Assessment:** Tue 15 Dec 2026, 2:00 PM, 2 hours, 25% of the module (from the course's "Assessment Dates and Details"). Project due 13 Jan 2027 (50%, out of scope here).
- **Course sections found:** General (Vulnerability Claim forum), Intro to Yara (lab, 8 Dec, videos), Project (skipped on request), Quiz 1, Labs, Notes, Assessments, Useful Links (OWASP Top 10, Cyber Wars book).
- **New since the 2026-11-19 notes:**
  - Notes: "CSSP Lecture Notes to date" SCORM (updated), "Automating-Security-Tasks" SCORM, complete slides PDF (re-uploaded), sql-injection, CommandInjection, InsecureUpload files.
  - Labs: Week 10 lab SCORM, Galway-Security-Lab-With-Launcher, installer, cssp-week11-logs lab.
  - Yara lab (videos only).
- **Read "CSSP Lecture Notes to date" SCORM (id 1601754, content v4).** Chapters (H1): Foundations · Threat modelling · Data hiding · OWASP Top 10:2025 · Cybersecurity signals · NTFS · Information disclosure · Malware and ransomware · Authentication and sessions · Cookies, sessions and access control · **SQL injection** · **OS command injection** · **Ethical hacking and the penetration-test process** (new) · **Malware artefacts and indicators of compromise** (new) · **Writing YARA rules** (new). The last five chapters are short (about 2,000 characters each). The first ten match the existing README.
  - SQL injection chapter adds: map structural choices (sort) to fixed options; check every query path incl. ORM raw SQL, custom filters, reports; scope the DB account (read-only reporting); concise error + correlation ID; test with O'Connor, unsupported sort, results stay in user's records, driver receives fixed query + separate values.
  - OS command injection chapter adds: prefer a library to a shell; if a subprocess is needed fix the executable, pass args individually, shell disabled; validate args (option injection); narrow worker (limited permissions), timeouts and size limits, don't mark failed jobs complete; protected logs; test filename with spaces = one argument, timeouts/nonzero exit.
  - Pen testing: written authorisation (owner, objectives, named testers); scope + stop conditions (assets, window, methods, exclusions, contacts, who can pause); evidence handling plan; scanner alert = lead; minimise personal data; findings = asset, condition, evidence, impact, fix; prioritise in context; agree owners/dates, retest, record resolved vs open.
  - IoCs: artefact = trace you can examine; IoC = trace/pattern used to hunt suspected compromise, value depends on context and corroboration. Sources: files/hashes, host activity (process creation, services, scheduled tasks), network (DNS, connections). Correlate on a timeline, record provenance and confidence, consider legitimate explanations; search telemetry, validate alerts, reassess stale domains/IPs.
  - YARA: matches patterns in files or memory. Clear purpose + provenance + revision date; several meaningful features (strings, byte patterns, file structure; generic headers are weak); explicit condition. Test known positives + clean/similar files; track misses (packed samples) and false positives. A match = evidence for investigation; measure scope and scan time; keep change history.
- **Read "Automating-Security-Tasks" SCORM (id 1622264).** Opens as a popup; read via `/pluginfile.php/2134479/mod_scorm/content/<rev>/index.html` (context id from the body class). Key points: automate repeatable decisions whose errors you can measure; keep a person for uncertain, high-impact or irreversible steps; give alerts an owner (Target 2013: alerts not acted on, US Senate staff report March 2014). 4624/4625 fields: target account, source address (context, not a person), logon type 2 local / 3 network / 10 remote desktop, sub status 0xC000006A bad password / 0xC0000064 unknown account. Pattern table: one account many failures one source = guessing; many accounts few failures one source = password spraying; unknown names = name guessing or typos; few failures then success = forgotten password; many people one address = busy office; one failure every 30 min = stale password in a job. "Where you count decides what you see." Same method for any log: parse to fields, count lines that don't parse, group, test rule on normal + suspicious data. pandas groupby per source IP. 4688: command line empty by default (needs process-creation auditing + "Include command line" policy); may contain passwords; missing command line = collection gap. Regex for encoded PowerShell (`-e/-en/-enc/-encodedcommand` + 8+ Base64 chars) finds a feature, not malice; context (Office parent → shell). Cloudflare 2 July 2019: regex backtracking exhausted CPU, 27 min outage, rule in "simulate" mode still ran → a detection rule is code: test, limit, staged rollout. Every rule has two error types (false positives, false negatives). Ask what evidence can't show: order, identity, missing records. Extra: Sigma rule (logsource, detection, condition, falsepositives, level).
- **Read "CSSP Week10 Lab" SCORM (id 1619971, context 2131568).** Tallow Hill Coffee (fictional Node.js/Express shop with planted flaws), practice only. Four static tools: ESLint + security plugin (risky calls like exec/eval; doesn't follow data into SQL/templates; false alarms) · Semgrep (project rules, e.g. request data reaching a DB call; only knows its rules) · Gitleaks (keys/tokens in files and Git history; misses values that match no rule) · npm audit (library versions with known flaws; doesn't read your code, can't tell if the vulnerable function is used). None find missing checks, missing headers, a visitor-controlled cookie, order ownership → need dynamic tests (curl, ZAP) or a person who knows the rules. Takeaway: a finding is a claim to check; three questions: can outside data reach this line, is it kept apart from the command, what harm could follow? Always say what the tools couldn't see.
- **Skipped (downloads, not read):** InsecureUpload.zip, CommandInjection, sql-injection, cssp-week11-logs, Galway-Security-Lab, installer. Yara lab = videos only (YARA chapter covers it). Project page, Vulnerability Claim forum and Quiz 1 skipped (project out of scope; no sample questions wanted).
- Closed the Chrome tab.

**Gap analysis (README vs lecture notes v4):** chapters 1–10 already covered. Missing from the README body: SQL injection and OS command injection (only in `notes/appendix-*`, now core lecture chapters), ethical hacking / pen-test process, malware artefacts and IoCs, YARA rules, automating security tasks (log analysis, detection rules, regex, Sigma), Week 10 static-analysis tools.

**README rewrite decisions:**
- Written exam (2 hours), so "MCQ strategy" is replaced by a written-answer method; MCQ-only tips removed.
- No sample questions or answers in the README, and no links to the MCQ pages (the files stay in `notes/`).
- 80/20: keep definitions, core tables, high-value figures and the main limits ("what it can't show"); drop low-yield detail (it stays in `notes/` and git history).
- New sections 11–16 added for the new topics. The `notes/` page titles still carry their old numbers (11–14); the README refers to them by name.

### 2026-12-13 (later): README review, figures, scenario practice

Request: review README again; add or improve text figures; check for missing definitions; check exam readiness; add a separate file of scenario-based sample questions with compact answers.

- **Review findings:** 14 terms used without explanation (XSS, WAF, least privilege, persistence, telemetry, packing, ORM, CWE/CVE, MITRE ATT&CK, IDOR/BOLA/BOPLA, static/dynamic testing, double extortion, false positive/negative). High-yield ideas without a figure: evidence limits, data vs instructions, SameSite, CSRF, enumeration timing, leaked-secret order, rule errors. The Week 4 "server decides" lab point had dropped out of the README.
- **README changes:** added "Key terms used throughout" table; "Idea 1 in practice" table (10 evidence types: shows / does not show); "Idea 4 in practice" figure (database, shell, browser: unsafe vs safe); Week 4 note under the 80/20 table; figures for enumeration timing, leaked-secret order, SameSite (with third-party footnote), CSRF flow, true/false positive/negative matrix; double extortion defined. Added a "Practise" link in Contents (link only; the README still holds no questions or answers). README now 765 lines, 38 KB.
- **New file `notes/written-practice.md`:** 32 scenario and analytical questions in 7 groups (foundations and threat modelling; data hiding and evidence; disclosure; malware; authentication, sessions and access control; injection; pen testing, IoCs, YARA and automation). Answers are 2–3 sentences, visible (not collapsed), following "what, why, limit, fix".
- Checks: all links and anchors resolve; no Q&A markers in the README; code fences balanced. Graph refreshed. Not committed.

**Open items:** same as before (notes/ title numbering; unread zip labs; YARA example is illustrative).

### 2026-12-13 (evening): materials folder, lab check, classmate notes, review pages

Request: make practice answers less compact and more learnable; check a classmate's notes site (cybersecurity section) for useful additions; check for missed lab content (Labs and Notes sections, two Yara videos); review the notes/ pages; download all course content into a well-structured folder.

- Labs section (441074) and Notes section (442854) list the same 14 items found earlier. 14 downloadable files, about 37 MB: week11 logs zip, installer.ps1, Galway-Security-Lab-With-Launcher.zip, CSSP-Command-Injection-Student.zip, CSSP-Week7-SQL-Injection-Lab.zip, Harbour-Dispatch-CTF.zip, Nightfall-Games-CTF.zip, CSSP-Week-6-Regular-Lab.zip, cssp-week5-v1.zip, cssp-week4-v1.zip, CSSP Complete Lecture Slides.pdf (3,136,854 bytes, newer than the repo copy), sql-injection.html, CommandInjection.zip, InsecureUpload.zip.
- **Chrome blocked automatic downloads after the first file.** Needs the user to allow "automatic downloads" for vlegalwaymayo.atu.ie in Chrome. Until then: copied 6 files whose byte sizes match Moodle exactly from ~/Downloads (user's earlier downloads) into `materials/labs/`. Not yet in the folder: installer.ps1, Galway zip, week4 zip, week5 zip, new slides PDF, sql-injection.html, CommandInjection.zip, InsecureUpload.zip.
- `materials/` layout: `lectures/`, `notes-files/`, `labs/<week-topic>/`, `labs/ctf/`. Files are kept as downloaded; nothing is executed.
- **Week 11 lab read** ("Log it, then catch it"; README + LAB-GUIDE-PRINTABLE.html, read from the zip without running anything). Part A: `auditpol` must have Logon success+failure auditing on, or no event is ever written; 4625 sub status 0xC000006A wrong password, 0xC0000064 unknown name, 0xC0000234 locked out, 0xC0000072 disabled; export and count (Group-Object); delete test accounts afterwards. Part B (Rushlight shop): log login_success, access_denied (reason not_signed_in / not_staff), admin_action, password_reset_requested; never log passwords or reset codes; a logging check asks who, what, when, from where. Behind a reverse proxy every request shows the proxy's IP (10.77.0.2); fix = proxy sets X-Forwarded-For AND app trusts exactly one proxy (`trustProxy: 1`). `trustProxy: true` trusts the whole header, which the visitor can forge: the attacker hides behind made-up addresses and an innocent source (office) gets blamed. Part C (detector): plain count of ≥10 failures per source catches attackers but flags the office and the stale-password job; add a time window (rate beats total); add distinct-account count (sprayer ≥3 accounts, or guesser ≥2× threshold) → 0 false alarms; then flag failures followed by a success (who got in). Forged log: detector misses the forger and flags the office. Takeaways: log the right events with a true source address; a detector is a measurable rule (false alarms and misses); a wrongly trusted input can aim your response at an innocent source.
- **Yara videos (Week 12, SharePoint/Stream, no transcript)** downloaded to `materials/videos/week12-yara/` (yara-lecture.mp4 7.5 min, yara-lab-walkthrough.mp4 about 5 min); slides read from extracted frames. Lecture: references VirusTotal/yara repo, VirusTotal Livehunt (YARA run on every uploaded file), signature-base and Elastic protections-artifacts rule sets. Rule = meta (notes, never affects a match) + strings ($ named) + condition (true/false). A lazy condition (`any of them`) is how the naive rule matched a text file. Three string kinds: text (modifiers nocase, wide, fullword, xor), hex (wildcard `??`, jump `[2]`, choice `( 01 | 02 )`), regex (`/TARN-[0-9A-F]+/`, for a value with a known shape like a mutex). "Use the strictest kind that still covers the family; each wildcard lets more harmless files match." Conditions: `uint16(0) == 0x5A4D` (MZ, Windows program), `filesize < 200KB`, `$a at 0`, `$a in (0..1024)`, `#a >= 3`, `2 of ($a,$b,$c)`, `any of them`, and/or/not. "Matching TARN anywhere is a weak claim; inside a small Windows program is a strong one." FP = harmless file matched; FN = harmful file missed; tuning = deciding which mistake costs more where the rule runs. pe module: `pe.imports("kernel32.dll","WriteProcessMemory")` + `CreateRemoteThread` + `wininet.dll InternetOpenA`; imports last longer than a mutex name (behaviour is costly to change); need all three because a debugger uses the first two legitimately. math module: packed = `pe.number_of_imports < 3` and a section `.pack0` with `math.entropy(...) > 7.5` (near 8 = compressed/encrypted); a harmless compressed program looks the same except the section name, which a new packer changes. Tuning loop: write from samples → run on bad (find FNs) → run on good/goodware set (find FPs) → adjust one change at a time, re-run everything. Speed: cheap checks first (size, first two bytes), avoid very short strings, regex last and anchored, test on a large folder. Lifespan: shared family traits not one sample's quirks; family/date/reference in meta; small named rules combined; review when a variant slips through. "A rule that fits one sample exactly is a slow way of writing its hash." A match means traits present / worth a look / maybe a known family; NOT malicious, NOT that it ran; a miss does not mean safe; YARA reads bytes and never runs the file. Lab (Tarn): Ex1_Naive (`$name = "TARN"` → matched threat_report_extract.txt FP; fixed with `and uint16(0) == 0x5A4D`), Ex2_Marker (hex `{ DE C0 AD 0B ?? ?? 54 4E }` + MZ + filesize < 200KB → 3 files incl. sample_c), Ex3_Imports (3 imports → 3), Ex4_Packed (→ sample_d_packed only), Ex5_Family (`Ex2_Marker or Ex3_Imports or Ex4_Packed` → 4). `check.py` verifies expected counts; `yara -s` shows which strings matched.
- **Classmate notes**: the site is a PDF reader; the CSSP notebook is one PDF (69 pages, Weeks 1–7 only), saved to `materials/classmate-notes/CSSP-Compiled-Notes-mmaarij.pdf`. Most content already in our notes. Gaps taken: threat actor types (cybercriminals, state-linked, insiders, opportunists); NTFS deletion (in-use flag flipped, $I30 entry removed, $Bitmap freed, bytes not zeroed) and 3 recovery outcomes (record+content, record only, fragments only → carving) + 3 destroyers (SSD TRIM, slot/cluster reuse, BitLocker/EFS); response path 4 stages (data store, application, representation, delivery); RaaS roles (developer, initial access broker, affiliate, infrastructure); BFLA = vertical (function-level) vs BOLA horizontal; random UUIDs do not replace authorisation (First American 2019, 800M docs, sequential docid).
- **Edits this round:**
  - README: 4625 sub status codes + "no audit, no evidence"; NTFS deletion mechanics and 3 recovery outcomes; 4-stage response path figure; RaaS line; BFLA label and why random IDs leak; Topic 15 rewritten from the Week 12 lecture (string kinds, conditions table, pe/math modules, tuning loop, speed/lifespan, match meaning); new "Logging and detection (Week 11 lab)" in Topic 16 (what to log, proxy/X-Forwarded-For figure, detector improvement table).
  - notes/11-lab-walkthroughs: added Week 10, Week 11 and Week 12 (YARA Tarn) sections. notes/12-calculations: entropy > 7.5, 0x5A4D little-endian, detector window example. notes/13-final-review-sheet: 3 memory tricks, 6 key numbers, 6 pairs. Appendices A–C: replaced the "beyond the core scope" banners (outdated) with links to README topics.
  - notes/last-minute-summary: YARA strings/conditions/modules/tuning; Week 11 logging line.
  - notes/written-practice: all answers rewritten to be explanatory (concept → reasoning → limit → fix, 4–6 sentences); added Q33 (trustProxy), Q34 (packed YARA), Q35 (YARA match ≠ verdict). Now 35 questions.
  - `materials/README.md` index; `materials/` added to .gitignore (about 75 MB, course-owned content).
- Link check: all internal links and anchors resolve (the slides PDF link uses %20 and exists).
- **Open:** 8 Moodle files not yet in `materials/` because Chrome blocks repeated automatic downloads (listed as "to add" in materials/README.md). Allow automatic downloads for vlegalwaymayo.atu.ie in Chrome (site settings) and re-run, or download them by hand. Not committed yet.

### 2026-12-13 (night): diagrams with diagram-design

Request: install https://github.com/cathrynlavery/diagram-design and replace the README's text figures with proper diagrams.

- Installed the skill by copying `skills/diagram-design/` from a shallow clone (commit d6783b4) into `~/.claude/skills/diagram-design` (personal Claude Code skill). Privacy: no server or telemetry; the only network use is Google Fonts when an HTML diagram is opened. Playwright is not installed, so previews were rendered with headless Chrome instead.
- Chose the shipped default skin (study notes, no brand). Canvas 960px wide (doc-inline) with type one step above the standard ramp (names 14px, sublabels 11px) so text stays legible when a Markdown viewer scales the image down.
- `diagrams/build/diagrams.py` + `dd.py` generate 24 diagrams into `diagrams/src/*.html`; every file passes the skill's `self_check.py` and `verify_geometry.py`; exported with `export_svg.py --system-fonts` to `diagrams/*.svg`, then width/height added to the root tag.
- README: 24 text figures replaced by `![alt](diagrams/<slug>.svg)`; 4 table-shaped figures (data vs instructions, malware categories, ransomware vs CIA, SameSite) turned into Markdown tables; 4 code-like blocks kept as text (response JSON, Argon2 string anatomy, YARA rule, pe/math snippet). Backup of the previous README in the session scratchpad only.
- Diagrams: risk-chain, defence-in-depth, hse-timeline, shostack-loop, system-model, ads-streams, evidence-timeline, ntfs-layout, deletion-recovery, response-path, safe-errors, timing-enumeration, leaked-secret, password-storage, session-sequence, csrf-flow, access-control, command-injection, pentest-lifecycle, ioc-chain, yara-tuning, detection-build, confusion-matrix, proxy-trust.
- Not changed: figures inside `notes/*.md` (still text). Not committed.
- **Follow-up (notes pages):** the `notes/` pages had no ASCII figures (only two code blocks in appendix A, kept as code); the earlier claim that they did was wrong. Added 4 new diagrams (sqli-anatomy, client-bypass, detector-evolution, yara-family; all pass self_check and verify_geometry) and placed 7 images: appendix A (sqli-anatomy replaces the 3-step list), appendix B (command-injection), appendix C (client-bypass above the bypass table), lab walkthroughs Week 11 (proxy-trust, detector-evolution) and Week 12 (yara-family), calculations (ntfs-layout). 28 diagrams in total; 31 image links, all resolve. last-minute-summary, final review sheet and written-practice left text-only for fast reading.

### 2026-12-15: detail added to thin topics; PDF

Request: check that important items have enough detail (Argon2id in particular); PDF copy of the README.

- Compared the README with all 182 slides and the Week 6 lab code (`student/ex1`, `student/ex3`). Several starred topics existed only as a figure or one line.
- **Topic 9 rewritten:** offline guessing threat, salt, Argon2id vs SHA-256, i/d/id variants, m/t/p settings, memory calculation, save and verify steps, record format (the old example had spaces that are not in the real format), limits, one-paragraph summary.
- **Other topics expanded:** risk terms and HSE (1); Four Questions, STRIDE controls (2); entropy, ADS (3); file intake decisions (5); cluster calculations, file-system comparison, recovery (6); safe errors, enumeration, fail closed (7); recovery order, controls (8); session steps, cookies, CSRF, access-control levels (10); SQLi forms (11); safe vs unsafe command (12); example finding (13).
- `README.pdf` is a generated copy of the README (pandoc + headless Chrome); rebuild it after README edits.
- **Open:** InsecureUpload (Moodle, Notes section) is still unread and not in the notes. Not committed.

### 2026-12-15 (later): checked against the exam email

Request: compare the lecturer's exam email with the README; change only what is needed.

- The email's chapter numbers match README topics 1–15. Topic 16 is not named.
- **Added:** exam plan; prioritising, control testing and residual risk (2); USN/log correlation example (6); evidence of data theft and recovery testing (8); CSRF token steps and refund pseudocode (10); safe file handling (12); evidence storage (13).
- The data-theft table, 1–3 risk scores, file-handling section and refund pseudocode are general practice, not taken from the slides.
- Fixed five broken bold markers. `README.pdf` rebuilt (use `-f gfm-tex_math_dollars`, or `$UsnJrnl:$J` becomes maths). Not committed.
