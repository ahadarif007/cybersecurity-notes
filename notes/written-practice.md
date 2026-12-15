[← README](../README.md) · [Last-minute summary](last-minute-summary.md)

# Scenario practice for the written exam

Scenarios that test reasoning, not recall. Answer in your head first (three or four sentences), then read the model
answer. Each answer explains the idea behind it, so you can reuse the reasoning on a question you have not seen.

**Answer pattern:** What it is → why it matters → limit (what it doesn't show) → fix or next check.

---

## Foundations and threat modelling

**1.** A hospital's antivirus detects suspicious activity overnight, but it is set to monitoring mode and nobody reviews
alerts until Monday. Ransomware spreads over the weekend. Which defensive layer failed, and what would you change?

> Defence in depth has three jobs: **prevent, detect and respond, recover**. Here detection worked, because the tool saw
> the activity, but **response failed**: a monitoring-only tool records an attack without stopping it, and an alert that
> nobody reads protects nobody. This is the pattern of the HSE attack in 2021. The fix is to switch the tool to blocking
> where that is safe, give every alert an owner with out-of-hours cover and an escalation path, and keep tested, offline
> backups so the recovery layer works if the others fail.

**2.** You have two open issues: an internet-facing admin API with no login, and a verbose error page on an internal
tool. Which do you fix first, and why?

> Risk combines **likelihood** (how easily the weakness is found and used) and **impact** (how bad the result is). The
> admin API is reachable by anyone on the internet, and automated scanners find such endpoints quickly, so likelihood is
> high; with no login, the impact is full control of the data. The internal error page is reachable only from inside and
> leaks technical detail, not data. So the admin API comes first. Risk ≈ likelihood × impact is a tool for **comparing**
> issues, not an exact measurement.

**3.** An admin deletes customer records, and afterwards nobody can tell who did it. Name the STRIDE threat, the
property it breaks and a fix.

> This is **Repudiation**: someone can deny an action because there is no trustworthy record of it. It breaks *
*accountability**, the property that every action can be traced to the person who did it. The fix is a protected,
> append-only audit log that records the user, the action, the record and the time. Admins must not be able to edit or
> delete it, otherwise the people being audited control their own evidence.

**4.** A product owner says, "We bought cyber insurance, so ransomware is no longer our problem." Respond.

> The four threat responses are **eliminate, mitigate, transfer and accept**. Insurance is **transfer**: it moves part
> of the *financial* impact to another party. It does not stop the attack, restore services, protect patients' or
> customers' data, or remove legal responsibility, and insurers usually require basic controls before they pay out. The
> organisation still needs prevention, detection and a tested recovery plan.

---

## Data hiding and evidence

**5.** Two company logos look identical, but one PNG is 300 KB larger. A colleague says, "Same picture, nothing to worry
about." What do you do?

> Steganography hides data **inside** a normal-looking carrier, so the picture looking the same proves nothing; it is
> designed to look the same. The size difference is a **clue**, not proof: it could be hidden data, appended bytes after
> the image end marker, or simply different compression or metadata. Compare the two files' hashes, inspect metadata and
> anything after the end of the image, and compare entropy block by block to locate where they differ. Only then decide
> what the extra bytes are.

**6.** `report.csv` matches its baseline SHA-256, but `dir /r` shows `report.csv:payload`. Is the file unchanged?

> NTFS files can hold more than one data stream. The normal hash covers only the **default (unnamed) stream**, so it
> proves the visible content is unchanged, but it says nothing about the **alternate data stream** `payload`, which was
> added alongside it. An ADS is not malicious by itself; Windows uses one (`Zone.Identifier`) to mark downloaded files. So
> read the named stream, find when and how it was created, and only then judge whether it is a threat.

**7.** Logs show three 4625 failures (type 3), then a 4624 success from the same source, a new Run key and a USBSTOR
entry. A manager says, "Someone stole data on a USB stick." How do you reply?

> Separate what the evidence **shows** from what it **suggests**. It shows three failed network logons (type 3) and then
> a success from the same source, a new program set to start at sign-in (a persistence technique), and that a USB storage
> device was connected. It does **not** show who was at the keyboard, that malware ran, or that any file was copied:
> USBSTOR records a device, not a transfer. Next, check process creation (4688), compare the Run key's target with a
> baseline, look for file-access records, and interview the user before drawing a conclusion.

**8.** A web server logs an event at 14:30 +02:00 and the firewall logs one at 12:31 UTC. Which happened first?

> Timestamps from different systems can only be compared in **one time zone**, so convert everything to UTC first. A
> +02:00 offset means the local clock is two hours ahead of UTC, so subtract it: 14:30 − 2:00 = **12:30 UTC**. The web
> server event therefore came about one minute before the firewall event. With a gap that small, also allow for clock
> drift between the two systems before treating the order as certain.

**9.** A file's $STANDARD_INFORMATION creation time is 1 September; its $FILE_NAME creation time is 28 September. A
colleague writes "timestomping confirmed". Correct the report.

> NTFS stores two sets of timestamps. $STANDARD_INFORMATION is the common set and is easy for tools to change; $
> FILE_NAME is stored with the name and changes less often. A mismatch is consistent with timestomping, but it is an *
*inconsistency to investigate**, not proof: copying, restoring from backup or some applications can also produce it.
> Check the USN journal and application logs around both dates, and test how copy and restore behave on that system,
> before concluding.

**10.** `report.csv` vanished. The USN journal shows `RENAME_OLD_NAME report.csv` and `RENAME_NEW_NAME cache.tmp` with
the same file reference, then the MFT record became unused. The app log shows account `report-service`. What can you
conclude?

> The same file reference in both rename records means it is one file that changed name, and the MFT record becoming
> unused means it was then **deleted**. So the file was renamed to `cache.tmp` and deleted. The USN journal records **what
** changed, not **which person or process** did it, and a service account such as `report-service` acts for a program,
> not a human. Check the job's settings and cleanup rules and any process telemetry before blaming anyone.

---

## Disclosure and safe failure

**11.** A profile API returns `recoveryToken`. The developer hides it with CSS. Is it fixed?

> **No.** CSS only changes what the page *displays*; the browser still receives the full JSON response, and anyone can
> read it in Developer Tools. Information disclosure is about what is **sent**, not what is shown. The fix is on the
> server: return only the fields this client needs (a response allowlist), and because the token was already exposed,
> rotate every recovery token that was sent.

**12.** A login page gives the same message for every failure, but unknown usernames get an answer in 5 ms and real ones
in 300 ms, every time. What is the issue and the fix?

> This is **username enumeration through timing**. For a real user, the server runs a slow password check; for an
> unknown user, it rejects at once. A **repeatable** time gap lets an attacker sort real accounts from fake ones, which
> makes password guessing much more efficient. The fix is to make both paths do comparable work (well-designed login
> libraries do this), add attempt limits, and monitor for many failed logins. One slow response proves nothing; the
> consistent gap is the problem.

**13.** An API key was pushed to a public repository and removed in the next commit an hour later. The developer says it
is fixed. What do you do?

> Git keeps **history**: the key is still in the earlier commit, and anyone who cloned or scanned the repository in that
> hour already has a copy. Deleting it from the latest version does not make the key stop working. The order is **contain,
revoke or rotate, investigate, clean**: restrict access to the repository, revoke the key and issue a new one, check the
> key's usage logs for misuse, then remove it from history. Revoking comes before cleaning because cleaning cannot recall
> copies that were already taken.

**14.** The permission service times out during a data export. The code currently allows the export "so users aren't
blocked". Evaluate.

> This is **failing open**: when the check cannot decide, the system says yes. OWASP 2025 lists poor handling of
> exceptional conditions (A10) for this reason: an attacker who can cause a timeout can then get data without permission.
> The code should **fail closed**: refuse the export, log the failure for the team, and show the user a generic message.
> An unavailable check has not granted permission.

---

## Malware and ransomware

**15.** An employee installs a "PDF converter" from an email link. The antivirus scan was clean, but a new process now
connects to an unknown address every few minutes. Assess.

> A program that looks useful but does something hidden is a **Trojan**, and getting a user to install it from an email
> is **social engineering**. A clean scan does not prove the file is harmless: signature detection only knows existing
> samples, and packing can hide the content. Regular outbound connections are consistent with the program contacting a
> controller. Isolate the host, trace the process tree, persistence and network activity, and reset the user's
> credentials. Deleting the installer is not enough, because the running program and its persistence remain.

**16.** A file share is encrypted. It syncs nightly to cloud storage, and the ransom note claims data was stolen. Plan
the recovery.

> A **sync copy** mirrors changes, so it may already hold the encrypted files; restore from **versioned or offline
backups** instead, and test that the restore works. Also separate the two harms: encryption damages **availability**,
> which a backup restores, while theft damages **confidentiality**, which no backup can undo. That is the double-extortion
> model. Do not trust the note either way: check network logs for large outbound transfers. Contain the attacker and reset
> credentials **before** restoring, or the attacker will encrypt the restored data again.

---

## Authentication, sessions and access control

**17.** A developer stores `SHA-256(password + one site-wide salt)`. Critique it.

> There are two problems. SHA-256 is designed to be **fast**, so an attacker with the database can test billions of
> guesses per second; password storage needs a deliberately **slow, memory-hard** function. One site-wide salt means two
> users with the same password still get the same hash, so one cracked hash reveals both. Use **Argon2id** through a
> trusted library, with a **random salt per password** and tuned cost settings (memory, iterations, parallelism).

**18.** Each login uses Argon2id with m = 64 MiB. Marketing expects 50 simultaneous logins. What is the risk?

> Argon2id is memory-hard on purpose: each verification needs its full memory setting **while it runs**. 50 × 64 MiB =
> 3,200 MiB ≈ **3.1 GiB** at the same time. The cost that slows attackers also costs the server, so a burst of logins
> could exhaust memory and take the site down (an availability problem). Benchmark on real hardware, and limit how many
> verifications run at once rather than weakening the settings.

**19.** After logging out, a tester replays the old session cookie and still gets `200`. Cause and fix?

> The session ID is the only thing that proves who you are on each request. Logout here only deleted the cookie from *
*the browser**; the server still treats that ID as valid, so anyone holding a copy can keep using it. The fix is *
*server-side revocation**: mark the session as ended on the server, so the old ID gets `401`. Also enforce an expiry
> time, so a stolen ID stops working even if nobody logs out.

**20.** After a shop changes its session cookie to `SameSite=Strict`, users arriving from email links appear logged out.
Explain, and recommend a setting.

> SameSite controls whether the browser sends a cookie on requests that start from **another site**. With **Strict** it
> never does, and a click on a link in an email counts as cross-site, so the first page loads without the session. **Lax**
> sends the cookie on top-level link navigation but not on cross-site form posts or background requests, which keeps the
> CSRF protection where it matters and suits a normal shop. Keep Strict for high-risk areas, such as an admin console.

**21.** `GET /api/orders/7201` checks ownership, but `GET /api/orders/7202/export` returns Omar's order to Lina. Name it
and fix it.

> This is **IDOR / BOLA** (OWASP API1), a **horizontal** access-control failure: one user reaches another user's record
> at the same privilege level. The order ID only says **which** object; it does not prove the requester may see it. Here
> the main route checks ownership but the export route does not. Every endpoint needs its own server-side check (requester
> owns the order **or** has the support role), returning `403` otherwise. Test every route, including exports and
> downloads.

**22.** A signed-in support agent opens a web page with a hidden form, and a refund is issued. Why did the role check
pass?

> This is **cross-site request forgery (CSRF)**. The malicious page made the agent's own browser send the refund
> request, and the browser attached the agent's valid session cookie automatically, so the server saw a genuine,
> authorised user. The role check was correct but answered the wrong question: it confirmed *who*, not whether the agent
*intended* the action. Fix it with validated CSRF tokens and origin checks, and never change state on GET. SameSite
> cookies help as an extra layer.

---

## Injection

**23.** Searching for "O'Neill" causes a database error. The developer bans apostrophes. Evaluate.

> The error shows that the input is joined straight into the SQL text: the apostrophe ends the string early and breaks
> the query's structure. That is the root cause of **SQL injection**, and an attacker can use the same gap with
`' OR 1=1 --`. Banning apostrophes breaks real names and misses other tricks. The fix is **parameter binding**, which
> sends the value separately so the database always treats it as data. Then test that O'Neill works and that the attack
> string is treated as plain text.

**24.** After parameter binding is added, a user changes `department=10` to `department=20` and sees another
department's staff. Is SQL injection back?

> No. Binding controls **how** a value reaches the database, and the query's structure is unchanged here; the user
> simply asked for a value they should not be allowed to ask for. That is **broken access control**, a separate problem.
> The server should take the department from the authenticated user's permitted scope, or check that the requested
> department is within it, rather than trusting a value the client sends.

**25.** A ping tool runs `ping ` + host with `shell=True`. Operations proposes running it as non-root instead of
changing the code. Evaluate.

> With `shell=True`, a shell reads the whole string, so input such as `8.8.8.8; id` adds a second command: **OS command
injection**. Running as non-root **limits the damage**, because injected commands get fewer permissions, but the
> attacker can still run commands, read what that account can read and reach the network. The fix is to remove the shell:
> pass an argument list such as `["ping", "--", host]` so the host is one argument, and validate it as a hostname or IP.
> Keep non-root as an extra layer.

---

## Penetration testing, IoCs, YARA and automation

**26.** During an authorised test, you reach a database of customer records that was outside the agreed scope. What do
you do?

> A penetration test is legal only because of **written authorisation**, and that authorisation covers only the agreed
> scope. Going further, even by accident, is unauthorised access and exposes real personal data. Treat it as a **stop
condition**: stop exploring, keep only the minimum evidence needed to show the issue exists, tell the agreed contact and
> record what happened. Testing that area needs a written change of scope first.

**27.** A scanner reports "outdated JavaScript library" on a client's site. Can it go straight into the report?

> No. A scanner matches version numbers and patterns, so its output is a **lead**, not a finding: the version may be
> backported or patched, or the flawed function may never be used. Confirm the version, whether the vulnerable code is
> reachable, and what an attacker could actually do. A good finding then states the affected asset, the observed
> condition, the evidence, the impact and the fix, prioritised by how important and reachable the asset is.

**28.** A threat feed lists an IP address, and your logs show one host connected to it once. Is the host compromised?

> Not on that alone. An indicator of compromise is a **lead whose value depends on context**: IP addresses are shared (
> cloud hosting, CDNs) and reassigned, so a listed address may now be harmless. Check the indicator's source, age and
> confidence, then build a **timeline** on the host: which process made the connection, whether new files or persistence
> appeared around that time. Several traces lining up is strong evidence; one connection is weak. Record your confidence
> in the conclusion.

**29.** A YARA rule matches the `MZ` header and the text "This program cannot be run in DOS mode". What is wrong with
it?

> Both features appear in nearly **every** Windows program, so the rule describes "a Windows executable", not a malware
> family, and will flood analysts with **false positives**. A good rule uses traits **distinctive** to the family: unusual
> strings, a byte pattern such as a configuration marker, or a combination of imports. Use `MZ` only as a cheap first
> filter, combine it with distinctive traits in the condition, and test on both malware samples and a set of clean,
> similar files.

**30.** Logs show one source IP with 1–2 failed logons on each of 40 different accounts within ten minutes. What is it,
and what do you check?

> One password tried against many accounts is **password spraying**. It stays under each account's lockout limit, which
> is why per-account counts miss it and you must count **distinct accounts per source**. Check first whether any account
> then logged in successfully from that source, because failures followed by a success show who got in. Then rate-limit or
> block the source and review MFA. Remember that a shared office or NAT address can also show many accounts per source, so
> confirm before acting.

**31.** A rule "alert on 5+ failures per account per day" flags the same account every day: one failure every 30
minutes, from a server. What is likely happening?

> A steady rhythm from one server, all day, looks like an automated **scheduled job using an old password**, not a
> person guessing. For the attack rule it is a **false positive**, but it is still a real fault to fix. A better rule
> looks at the **rate** within a short time window rather than a daily total, and adds context such as the source host.
> Fix the job's stored credential and the alert disappears.

**32.** Semgrep, ESLint and npm audit report nothing, yet users can read each other's orders. How?

> Static tools search the code for patterns their rules describe, such as a risky function call or a known flawed
> library. A **missing ownership check** is an *absence*: there is no bad line to match, and the tools do not know the
> business rule that only the owner may read an order. Finding it needs **dynamic testing** (requesting another user's
> order with curl or ZAP) or a reviewer who knows the rules. A clean scan means "no known patterns found", not "secure".

**33.** An app sits behind a reverse proxy. Every failed login in its log shows the same address, 10.77.0.2. A developer
sets the framework to trust the `X-Forwarded-For` header fully (`trustProxy: true`). Evaluate.

> Behind a proxy, the app's direct sender is always the proxy, so every line shows the proxy's address and per-source
> detection cannot tell users apart. The proxy should pass the real address in `X-Forwarded-For`, but that header is just
> text, and a visitor can write their own. Trusting the **whole** header lets an attacker choose which address the log
> records: they can hide behind made-up addresses, or make an innocent source look guilty. Trust **exactly one** proxy (
`trustProxy: 1`), so the app reads only the address your own proxy added.

**34.** A YARA rule built from strings catches three samples of a family but misses a fourth that is packed. How would
you catch it, and what is the risk?

> **Packing** compresses or encrypts the program, so its readable strings are no longer in the file and a string rule
> cannot see them. Instead, describe the **structure**: packed programs usually import very few functions and contain a
> section that looks like random noise, with entropy close to 8 (for example `pe.number_of_imports < 3` and a section with
> entropy above 7.5). The risk is that a legitimate compressed program looks the same, so add a distinguishing trait and
> test against goodware. Combine the rules into one family rule.

**35.** A YARA rule matches a file on a staff laptop. The manager wants the laptop wiped and the user disciplined.
Respond.

> YARA only reads bytes and reports that the **described traits are present**. A match means the file is worth a closer
> look and may belong to a known family; it does **not** prove the file is malicious or that it ever ran. Check where the
> file came from, its signer, whether it executed (process creation, persistence) and any network activity, then decide.
> Act on corroborated evidence, not on a single match. Equally, a miss would not have proved the laptop clean.

---

[← README](../README.md) · [Last-minute summary](last-minute-summary.md)
