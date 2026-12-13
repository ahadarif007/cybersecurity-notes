"""Builds every README diagram as diagram-design HTML in ../src/.

Run:  python3 -I diagrams.py
Then export each file to ../<slug>.svg with the skill's export_svg.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dd import (D, row, ACCENT, MUTED, INK, SOFT, LINK, PAPER, RULE_SOLID, SANS, MONO,
                NAME, SUB, EYEBROW)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")
ALL = []


def diagram(fn):
    ALL.append(fn)
    return fn


# 1. Foundations -------------------------------------------------------------
@diagram
def risk_chain():
    d = D("risk-chain", "Threat, vulnerability, impact",
          "A threat exploits a vulnerability, which leads to an impact; risk combines likelihood and impact.",
          "Flowchart", 216)
    row(d, 32, 96, [
        ("Threat", ["what could cause harm", "e.g. internet scanning"], 220, "external"),
        ("Vulnerability", ["the weakness it uses", "e.g. admin API, no login"], 220, "focal"),
        ("Impact", ["the harm that follows", "e.g. records read or changed"], 220, "backend"),
    ], labels=["exploits", "leads to"])
    d.callout(480, 184, "Risk ≈ likelihood × impact: a way to compare and prioritise, not an exact number.", anchor="middle")
    return d


@diagram
def defence_in_depth():
    d = D("defence-in-depth", "Layered defence",
          "An attack meets prevention first; if that fails, detection and response; if that fails, recovery.",
          "Layer flow", 200)
    row(d, 32, 96, [
        ("Attack", ["phishing, exploit"], 140, "input"),
        ("Prevent", ["patching, MFA", "least privilege"], 180, "backend"),
        ("Detect & respond", ["monitoring, alert", "review, response"], 180, "focal"),
        ("Recover", ["tested backups", "recovery plans"], 180, "store"),
    ], labels=[None, "if fails", "if fails"])
    d.callout(480, 172, "No single layer is perfect: each one catches what the layer before it missed.", anchor="middle")
    return d


@diagram
def hse_timeline():
    d = D("hse-timeline", "HSE ransomware, 2021",
          "Timeline: a phishing email on 18 March gave a foothold, antivirus detected activity on 31 March but only monitored, and ransomware ran on 14 May.",
          "Timeline", 280)
    xs = [160, 480, 800]
    y = 88
    d.line(64, y, 900, y, color=RULE_SOLID, head=False, width=1.5)
    events = [
        ("18 Mar 2021", "Phishing email", ["malicious Excel file", "attacker gains a foothold"], False),
        ("31 Mar 2021", "Activity detected", ["antivirus in monitoring", "mode: blocks nothing"], True),
        ("14 May 2021", "Ransomware runs", ["services encrypted", "nationwide disruption"], False),
    ]
    for x, (date, name, subs, focal) in zip(xs, events):
        col = ACCENT if focal else MUTED
        d.text(x, 48, date.upper(), size=EYEBROW + 1, color=col, anchor="middle", spacing="0.14em")
        d.raw(f'<line x1="{x}" y1="60" x2="{x}" y2="{y - 12}" stroke="{RULE_SOLID}"/>', layer="under")
        fill = "rgba(191,69,32,0.08)" if focal else PAPER
        d.raw(f'<circle cx="{x}" cy="{y}" r="9" fill="{PAPER}"/><circle cx="{x}" cy="{y}" r="9" fill="{fill}" stroke="{ACCENT if focal else INK}" stroke-width="1.2"/>', layer="nodes")
        d.text(x, 136, name, size=NAME, color=ACCENT if focal else INK, font=SANS, anchor="middle", weight="600")
        for i, s in enumerate(subs):
            d.text(x, 160 + i * 18, s, anchor="middle")
    d.callout(480, 244, "Detection worked; response did not. Nobody acted for six weeks.", anchor="middle")
    return d


# 2. Threat modelling --------------------------------------------------------
@diagram
def shostack_loop():
    d = D("shostack-loop", "Shostack's Four Questions",
          "A loop of four questions: what are we working on, what can go wrong, what are we going to do, and did we do a good job, repeated when the design changes.",
          "Loop", 328)
    w, h = 320, 88
    tl, tr, br, bl = (72, 32), (568, 32), (568, 208), (72, 208)
    d.node(*tl, w, h, "1. What are we working on?", ["scope, users, data, boundaries"])
    d.node(*tr, w, h, "2. What can go wrong?", ["data flows, trust boundaries,", "STRIDE"], kind="focal")
    d.node(*br, w, h, "3. What are we going to do?", ["choose and justify a response"])
    d.node(*bl, w, h, "4. Did we do a good job?", ["review coverage, assumptions"])
    d.line(392, 76, 567, 76, color=ACCENT)
    d.line(728, 120, 728, 207)
    d.line(568, 252, 393, 252)
    d.line(232, 208, 232, 121, dashed=True)
    d.label(0, 164, "repeat on change", side="right", x_line=232)
    d.callout(480, 170, "A loop, not a one-off.", anchor="middle")
    return d


@diagram
def system_model():
    d = D("system-model", "A simple system model",
          "Data-flow model: a browser user sends a note across the trust boundary to the web app, which reads and writes the database and calls an external payment API.",
          "Data flow", 344)
    bx = 300
    d.raw(f'<line x1="{bx}" y1="40" x2="{bx}" y2="264" stroke="rgba(191,69,32,0.55)" stroke-width="1.2" stroke-dasharray="4,4"/>', layer="under")
    d.text(bx - 12, 28, "UNTRUSTED", size=EYEBROW + 1, color=SOFT, anchor="end", spacing="0.14em")
    d.text(bx + 12, 28, "SERVER SIDE · TRUSTED", size=EYEBROW + 1, color=SOFT, spacing="0.14em")
    d.text(bx, 288, "TRUST BOUNDARY", size=EYEBROW + 1, color=ACCENT, anchor="middle", spacing="0.14em")
    d.node(40, 108, 184, 80, "Browser", ["actor"], kind="input")
    d.node(388, 108, 200, 80, "Web app", ["process"], kind="focal")
    d.node(708, 48, 216, 72, "Database", ["data store"], kind="store")
    d.node(708, 176, 216, 72, "Payment API", ["external system"], kind="external")
    d.line(224, 148, 387, 148)
    d.label(338, 148, "note")
    d.elbow([(588, 128), (640, 128), (640, 84), (707, 84)])
    d.elbow([(588, 168), (640, 168), (640, 212), (707, 212)], color=LINK)
    d.legend(304, [("input", "Actor"), ("backend", "Process"), ("store", "Data store"),
                   ("external", "External"), ("security", "Trust boundary")])
    return d


# 3. Data hiding -------------------------------------------------------------
@diagram
def ads_streams():
    d = D("ads-streams", "NTFS alternate data streams",
          "One NTFS file can hold a default stream plus named streams such as :review and the legitimate :Zone.Identifier; a normal hash covers only the default stream.",
          "Tree", 320)
    d.node(32, 108, 216, 72, "report.csv", ["what a listing shows"], kind="store")
    d.node(360, 24, 568, 64, "(default stream)", ["the only stream a normal hash covers"])
    d.node(360, 112, 568, 64, ":review", ["named stream · dir /r · Get-Item -Stream *"], kind="focal")
    d.node(360, 200, 568, 64, ":Zone.Identifier", ["legitimate: records where a download came from"], kind="external")
    d.elbow([(248, 126), (296, 126), (296, 56), (359, 56)])
    d.line(248, 144, 359, 144, color=ACCENT)
    d.elbow([(248, 162), (296, 162), (296, 232), (359, 232)])
    d.callout(480, 300, "A matching hash proves the visible content only.", anchor="middle")
    return d


# 5. Signals -----------------------------------------------------------------
@diagram
def evidence_timeline():
    d = D("evidence-timeline", "Reading Windows evidence on one timeline",
          "Timeline of three failed network logons, a success from the same source, a new Run key and a USB device, which together warrant investigation but prove neither malware nor theft.",
          "Timeline", 352)
    xs = [140, 373, 606, 840]
    y = 84
    d.line(56, y, 904, y, color=RULE_SOLID, head=False, width=1.5)
    ev = [
        ("10:14–10:16", "3 failed logons", ["4625 · type 3", "network logon"]),
        ("10:18", "Successful logon", ["4624", "same account + source"]),
        ("10:21", "New startup entry", ["Run key", "persistence technique"]),
        ("10:24", "USB device seen", ["USBSTOR", "a device, not a copy"]),
    ]
    for x, (t, name, subs) in zip(xs, ev):
        d.text(x, 48, t, size=EYEBROW + 1, color=MUTED, anchor="middle", spacing="0.1em")
        d.raw(f'<line x1="{x}" y1="58" x2="{x}" y2="{y - 12}" stroke="{RULE_SOLID}"/>', layer="under")
        d.raw(f'<circle cx="{x}" cy="{y}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>', layer="nodes")
        d.text(x, 128, name, size=NAME, color=INK, font=SANS, anchor="middle", weight="600")
        for i, s in enumerate(subs):
            d.text(x, 152 + i * 18, s, anchor="middle")
    d.node(140, 232, 680, 88, "Warrants investigation", [
        "does NOT show who was present, that malware ran,", "or that any file was copied"], kind="focal")
    return d


# 6. NTFS --------------------------------------------------------------------
@diagram
def ntfs_layout():
    d = D("ntfs-layout", "Where NTFS evidence lives",
          "Layers from disk image to partition, volume, MFT record and attributes; a file's clusters map from file positions (VCN) to volume positions (LCN 120, 121, 900); the last cluster holds 1,208 bytes of data and 2,888 bytes of slack.",
          "Layers and mapping", 508)
    d.eyebrow_text(32, 28, "Layers: inspect from the outside in")
    row(d, 44, 72, [
        ("Disk image", [], 148, "store"),
        ("Partition", [], 148, "backend"),
        ("Volume", [], 148, "backend"),
        ("MFT record", ["1,024 bytes"], 148, "backend"),
        ("Attributes", ["$SI 0x10 · $FN 0x30", "$DATA 0x80"], 168, "focal"),
    ], gap=40)
    d.eyebrow_text(32, 172, "Data runs: file position (VCN) → volume position (LCN)")
    cols = [(96, "0", "120"), (264, "1", "121"), (672, "2", "900")]
    for x, v, l in cols:
        d.node(x, 188, 136, 48, f"VCN {v}", [], kind="input")
        d.node(x, 300, 136, 48, f"LCN {l}", [], kind="store")
        d.line(x + 68, 236, x + 68, 299)
    d.label(0, 268, "run 1", side="right", x_line=164)
    d.label(0, 268, "run 2", side="right", x_line=740)
    d.text(536, 330, "…  other files' clusters  …", color=SOFT, anchor="middle")
    d.eyebrow_text(32, 396, "Last cluster of a 9,400-byte file (4,096-byte clusters)")
    x0, x1 = 32, 928
    split = x0 + round((x1 - x0) * 1208 / 4096 / 4) * 4
    d.raw(f'<rect x="{x0}" y="412" width="{split - x0}" height="40" fill="rgba(45,49,66,0.14)" stroke="{INK}"/>'
          f'<rect x="{split}" y="412" width="{x1 - split}" height="40" fill="rgba(191,69,32,0.06)" stroke="{ACCENT}" stroke-dasharray="4,3"/>', layer="nodes")
    d.text((x0 + split) / 2, 437, "file data · 1,208 B", color=INK, anchor="middle")
    d.text((split + x1) / 2, 437, "slack · 2,888 B · allocated, not file content", color=ACCENT, anchor="middle")
    d.callout(480, 488, "Slack can still hold old data from whatever used the cluster before.", anchor="middle")
    return d


@diagram
def deletion_recovery():
    d = D("deletion-recovery", "What survives an NTFS deletion",
          "Flowchart: after deletion, if the MFT record was reused only content fragments remain; if the record is free and the clusters are intact, full recovery; if the clusters were overwritten, only the record remains.",
          "Flowchart", 568)

    def diamond(cx, cy, l1, l2):
        hw, hh = 112, 48
        d.raw(f'<polygon points="{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}" fill="{PAPER}"/>'
              f'<polygon points="{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}" fill="#ffffff" stroke="{INK}"/>', layer="nodes")
        d.text(cx, cy - 2, l1, size=13, color=INK, font=SANS, anchor="middle", weight="600")
        d.text(cx, cy + 16, l2, size=13, color=INK, font=SANS, anchor="middle", weight="600")

    d.node(32, 24, 260, 80, "File deleted", ["in-use flag cleared, clusters", "freed; bytes not wiped"], kind="input")
    diamond(162, 192, "MFT record", "still free?")
    diamond(162, 368, "Data clusters", "still intact?")
    d.node(392, 156, 536, 72, "Content fragments only", ["no name or times · recover by file carving"], kind="external")
    d.node(392, 332, 536, 72, "Full recovery", ["name, timestamps and complete content"], kind="focal")
    d.node(392, 448, 536, 72, "Record only", ["prove it existed and was deleted · content gone"], kind="store")
    d.line(162, 104, 162, 143)
    d.line(274, 192, 391, 192)
    d.label(332, 192, "no")
    d.line(162, 240, 162, 319)
    d.label(0, 280, "yes", side="right", x_line=162)
    d.line(274, 368, 391, 368, color=ACCENT)
    d.label(332, 368, "yes")
    d.elbow([(162, 416), (162, 484), (391, 484)])
    d.label(276, 484, "no", side="below")
    d.callout(480, 552, "SSD TRIM, cluster reuse and encryption destroy what is left.", anchor="middle")
    return d


# 7. Disclosure --------------------------------------------------------------
@diagram
def response_path():
    d = D("response-path", "The outgoing response path",
          "Four stages a response passes through, data store, application, representation and delivery, each with its own disclosure question.",
          "Steps", 196)
    row(d, 32, 104, [
        ("Data store", ["needed for", "this task?"], 188, "store"),
        ("Application", ["may this person", "see each value?"], 188, "focal"),
        ("Representation", ["only intended", "fields in output?"], 188, "backend"),
        ("Delivery", ["headers and caches", "don't widen access?"], 188, "backend"),
    ])
    d.callout(480, 172, "The client receives everything sent; hiding a field on the page is not a fix.", anchor="middle")
    return d


@diagram
def safe_errors():
    d = D("safe-errors", "Failing safely",
          "A failure produces a generic message with a reference for the user and a detailed entry with the same reference in the team log.",
          "Flowchart", 312)
    d.node(32, 92, 200, 72, "Failure", ["error, timeout, bug"], kind="input")
    d.node(336, 24, 592, 88, "User sees", [
        "\"We could not complete that request. Ref R7Q2.\"",
        "no stack trace, query, paths or versions"])
    d.node(336, 152, 592, 88, "Team log", [
        "R7Q2 + event, time, technical context",
        "no secrets"], kind="store")
    d.elbow([(232, 116), (280, 116), (280, 68), (335, 68)])
    d.elbow([(232, 140), (280, 140), (280, 196), (335, 196)])
    d.callout(480, 288, "The shared reference links the two, so support can find the detail.", anchor="middle")
    return d


@diagram
def timing_enumeration():
    d = D("timing-enumeration", "Username enumeration by timing",
          "Bar chart: unknown usernames are rejected in about 5 ms, real ones take about 300 ms because of the password check, so the gap reveals real accounts.",
          "Bar chart", 236)
    x0, scale = 260, 600 / 300
    rows = [(40, "Unknown user", "rejected at once", 5, False),
            (112, "Real user", "slow password check", 300, True)]
    for y, name, sub, ms, focal in rows:
        d.text(x0 - 20, y + 16, name, size=NAME, color=INK, font=SANS, anchor="end", weight="600")
        d.text(x0 - 20, y + 34, sub, anchor="end")
        w = max(4, round(ms * scale))
        col = ACCENT if focal else MUTED
        fill = "rgba(191,69,32,0.10)" if focal else "rgba(79,93,117,0.18)"
        d.raw(f'<rect x="{x0}" y="{y}" width="{w}" height="40" fill="{fill}" stroke="{col}"/>', layer="nodes")
        d.text(x0 + w + 12, y + 25, f"{ms} ms", color=col, anchor="start", weight="600")
    d.raw(f'<line x1="{x0}" y1="28" x2="{x0}" y2="168" stroke="{RULE_SOLID}"/>', layer="under")
    d.callout(480, 212, "One slow reply proves nothing; a repeatable gap reveals real accounts.", anchor="middle")
    return d


@diagram
def leaked_secret():
    d = D("leaked-secret", "Responding to a leaked secret",
          "Four steps in order: contain access, revoke or rotate the key, investigate its use, then clean it from history.",
          "Steps", 196)
    row(d, 32, 104, [
        ("Contain", ["block access to the", "exposed files"], 188, "backend"),
        ("Revoke / rotate", ["kill the old value;", "issue a new one"], 188, "focal"),
        ("Investigate", ["check logs for use;", "preserve evidence"], 188, "backend"),
        ("Clean", ["remove from history", "and other copies"], 188, "backend"),
    ])
    d.callout(480, 172, "Revoke before cleaning: copies already taken work until the key is killed.", anchor="middle")
    return d


# 9. Passwords ---------------------------------------------------------------
@diagram
def password_storage():
    d = D("password-storage", "Saving and verifying a password",
          "Saving generates a random salt and stores the Argon2id hash with its salt and settings; verifying reruns Argon2id with the stored salt and costs and compares the results.",
          "Process", 332)
    d.eyebrow_text(32, 28, "Save (registration)")
    row(d, 40, 88, [
        ("Password", ["typed by the user"], 188, "input"),
        ("New random salt", ["unique per password"], 188, "backend"),
        ("Argon2id", ["slow, memory-hard"], 188, "focal"),
        ("Store record", ["hash + salt + settings"], 188, "store"),
    ])
    d.eyebrow_text(32, 176, "Verify (login)")
    row(d, 188, 88, [
        ("Login attempt", ["typed password"], 188, "input"),
        ("Load record", ["stored salt + costs"], 188, "store"),
        ("Argon2id", ["same salt, same costs"], 188, "backend"),
        ("Equal?", ["match → sign in"], 188, "backend"),
    ])
    d.callout(480, 312, "Nothing is ever decrypted: the check recomputes and compares.", anchor="middle")
    return d


# 10. Sessions ---------------------------------------------------------------
@diagram
def session_sequence():
    d = D("session-sequence", "From password to session",
          "Sequence: the browser signs in over HTTPS, the server sets a random session ID cookie, later requests send only the ID, and the server checks the session and permission before returning permitted fields.",
          "Sequence", 436)
    bx, sx = 200, 560
    d.node(bx - 100, 24, 200, 48, "Browser", [], kind="input")
    d.node(sx - 100, 24, 200, 48, "Server", [], kind="backend")
    for x in (bx, sx):
        d.raw(f'<line x1="{x}" y1="72" x2="{x}" y2="412" stroke="{RULE_SOLID}" stroke-dasharray="4,4"/>', layer="under")

    def msg(y, a, b, text, color=MUTED, dashed=False):
        d.line(a, y, b - (1 if b > a else -1), y, color=color, dashed=dashed)
        d.text((a + b) / 2, y - 10, text, color=color if color != MUTED else INK, anchor="middle")

    msg(120, bx, sx, "sign in: password over HTTPS")
    d.text(sx + 16, 124, "verify, create session", color=MUTED)
    msg(176, sx, bx, "Set-Cookie: random session ID", dashed=True)
    msg(248, bx, sx, "later request, Cookie: ID only")
    d.text(sx + 16, 240, "1. session valid?", color=INK)
    d.text(sx + 16, 258, "   no → 401", color=ACCENT)
    d.text(sx + 16, 284, "2. allowed for this record?", color=INK)
    d.text(sx + 16, 302, "   no → 403", color=ACCENT)
    msg(360, sx, bx, "200 + only the permitted fields", color=ACCENT, dashed=True)
    d.callout(760, 404, "The cookie carries an ID, never the password.", anchor="middle")
    return d


@diagram
def csrf_flow():
    d = D("csrf-flow", "Cross-site request forgery",
          "A malicious page makes the signed-in agent's own browser post a refund request with the session cookie attached, so the server's role check passes.",
          "Flowchart", 236)
    row(d, 32, 88, [
        ("Evil page", ["hidden form,", "auto-submits"], 196, "security"),
        ("Agent's browser", ["signed in to the shop"], 196, "input"),
        ("Shop server", ["refund issued"], 196, "focal"),
    ], labels=["submits", "post + cookie"])
    d.callout(480, 172, "The cookie is attached automatically, so the role check passes.", anchor="middle")
    d.text(480, 204, "Fix: CSRF tokens, origin checks, no state change on GET; SameSite as an extra layer", anchor="middle")
    return d


@diagram
def access_control():
    d = D("access-control", "Three ways access control fails",
          "From a customer who owns order 7201: vertical failure reaches a support-only refund, horizontal failure reads another customer's order, property failure exposes a forbidden field.",
          "Directions", 448)
    d.node(32, 180, 264, 96, "The correct check", ["owner OR support role,", "from server-side data,", "on every route"], kind="security")
    d.node(380, 188, 200, 80, "Lina", ["customer · owns 7201"], kind="input")
    d.node(360, 24, 240, 72, "Issue a refund", ["support role only · API5"])
    d.node(700, 192, 228, 72, "Read Omar's order", ["order 7202 · API1"])
    d.node(360, 360, 240, 72, "Read a hidden field", ["right record · API3"])
    d.line(480, 188, 480, 97, color=ACCENT)
    d.label(0, 142, "vertical · BFLA", side="right", x_line=480, color=ACCENT)
    d.line(580, 228, 699, 228)
    d.label(640, 228, "horizontal", side="above")
    d.label(640, 228, "BOLA / IDOR", side="below")
    d.line(480, 268, 480, 359)
    d.label(0, 314, "property · BOPLA", side="right", x_line=480)
    return d


# 12. Command injection -------------------------------------------------------
@diagram
def command_injection():
    d = D("command-injection", "Why a shell turns data into commands",
          "Unsafe path: input is joined into one string that a shell parses into two commands. Safe path: input is passed as one argument in a list with no shell.",
          "Process", 296)
    d.text(32, 28, "UNSAFE · SHELL=TRUE", size=EYEBROW + 1, color=ACCENT, spacing="0.14em")
    row(d, 40, 88, [
        ("Input", ["8.8.8.8; id"], 172, "input"),
        ("One string", ["\"ping -c 2 \" + host"], 204, "backend"),
        ("Shell parses it", ["; separates commands"], 204, "security"),
        ("Two commands run", ["ping, then id"], 204, "focal"),
    ])
    d.text(32, 172, "SAFE · NO SHELL", size=EYEBROW + 1, color=MUTED, spacing="0.14em")
    row(d, 184, 88, [
        ("Input", ["8.8.8.8; id"], 172, "input"),
        ("Argument list", ["[\"ping\",\"--\",host]"], 204, "backend"),
        ("Program starts", ["no shell involved"], 204, "backend"),
        ("One argument", ["rejected as a host"], 204, "store"),
    ])
    return d


# 13. Pen testing -------------------------------------------------------------
@diagram
def pentest_lifecycle():
    d = D("pentest-lifecycle", "The penetration test",
          "Four stages: agree authorisation and scope, test to objectives, report each finding with evidence and a fix, then retest.",
          "Steps", 216)
    row(d, 32, 124, [
        ("Agree", ["written authorisation", "scope + stop rules", "evidence handling"], 200, "focal"),
        ("Test", ["work to objectives", "observe ≠ conclude", "minimal personal data"], 200, "backend"),
        ("Report", ["asset, condition,", "evidence, impact,", "fix, priority"], 200, "backend"),
        ("Retest", ["agree owners, dates", "retest the fix", "record open items"], 200, "backend"),
    ], gap=32)
    d.callout(480, 196, "Without written authorisation, testing is an offence.", anchor="middle")
    return d


# 14. IoCs --------------------------------------------------------------------
@diagram
def ioc_chain():
    d = D("ioc-chain", "Indicators are stronger together",
          "An unfamiliar file, a process started from it, an outbound connection and a new scheduled task are weak alone but strong when they line up on one timeline.",
          "Chain", 224)
    boxes = row(d, 32, 88, [
        ("Unfamiliar file", ["weak alone"], 188, "external"),
        ("Process started", ["from that file"], 188, "backend"),
        ("Outbound connection", ["unknown address"], 188, "backend"),
        ("New scheduled task", ["persistence"], 188, "backend"),
    ])
    y = 152
    d.raw(f'<path d="M32,{y - 8} L32,{y} L928,{y} L928,{y - 8}" fill="none" stroke="{ACCENT}" stroke-width="1.2"/>', layer="under")
    d.callout(480, 196, "Stronger together, on one timeline, with legitimate explanations ruled out.", anchor="middle", color=ACCENT)
    return d


# 15. YARA --------------------------------------------------------------------
@diagram
def yara_tuning():
    d = D("yara-tuning", "The YARA tuning loop",
          "Write a rule from samples, run it on malware to find misses, run it on goodware to find false alarms, adjust one thing and re-run everything.",
          "Loop", 260)
    boxes = row(d, 32, 96, [
        ("Write", ["from the samples"], 188, "backend"),
        ("Run on bad", ["find misses", "(false negatives)"], 188, "backend"),
        ("Run on good", ["find false alarms", "(goodware set)"], 188, "focal"),
        ("Adjust", ["one change", "at a time"], 188, "backend"),
    ])
    x_last = boxes[3][0] + 94
    x_first = boxes[0][0] + 94
    d.elbow([(x_last, 128), (x_last, 176), (x_first, 176), (x_first, 129)], dashed=True)
    d.label(480, 176, "re-run everything", side="below")
    d.callout(480, 236, "Done when it has run on both sets and you can say what it still misses.", anchor="middle")
    return d


# 16. Automation --------------------------------------------------------------
@diagram
def detection_build():
    d = D("detection-build", "Building a detection",
          "Six steps: parse lines, count parse failures, group, propose a rule, test it on normal and attack data, and state its errors.",
          "Process", 316)
    top = row(d, 32, 88, [
        ("Parse lines", ["into fields"], 256, "backend"),
        ("Count parse failures", ["a gap is a blind spot"], 256, "backend"),
        ("Group", ["per source, account, time"], 256, "backend"),
    ], gap=64)
    bot = row(d, 184, 88, [
        ("Propose a rule", ["e.g. failures per window"], 256, "backend"),
        ("Test on both", ["normal AND attack data"], 256, "focal"),
        ("State its errors", ["false positives, misses"], 256, "backend"),
    ], gap=64)
    x3 = top[2][0] + 128
    x4 = bot[0][0] + 128
    d.elbow([(x3, 120), (x3, 152), (x4, 152), (x4, 183)])
    d.callout(480, 300, "A detection rule is code: test it, limit it, roll it out in stages.", anchor="middle")
    return d


@diagram
def confusion_matrix():
    d = D("confusion-matrix", "Every rule makes two kinds of mistake",
          "Two-by-two matrix: real attacks give true positives when the rule alerts and false negatives when it stays quiet; normal activity gives false positives when it alerts and true negatives when quiet.",
          "Matrix", 284)
    cx = [272, 608]
    d.text(cx[0] + 160, 36, "RULE ALERTS", size=EYEBROW + 1, color=MUTED, anchor="middle", spacing="0.14em")
    d.text(cx[1] + 160, 36, "RULE STAYS QUIET", size=EYEBROW + 1, color=MUTED, anchor="middle", spacing="0.14em")
    rows = [(52, "Real attack"), (156, "Normal activity")]
    cells = {
        (0, 0): ("True positive", ["caught"], "backend"),
        (0, 1): ("False negative", ["missed attack"], "focal"),
        (1, 0): ("False positive", ["noise; analysts tire"], "focal"),
        (1, 1): ("True negative", ["correctly quiet"], "backend"),
    }
    for r, (y, lab) in enumerate(rows):
        d.text(248, y + 50, lab, size=NAME, color=INK, font=SANS, anchor="end", weight="600")
        for c in range(2):
            name, sub, kind = cells[(r, c)]
            d.node(cx[c], y, 320, 88, name, sub, kind=kind)
    d.callout(480, 276, "Measure both errors; tuning decides which costs more where the rule runs.", anchor="middle")
    return d


@diagram
def proxy_trust():
    d = D("proxy-trust", "Logging the real address behind a proxy",
          "With trustProxy set to 1 the app logs the visitor's real address added by its own proxy; with trustProxy true it believes a forged X-Forwarded-For header and logs a made-up address.",
          "Process", 340)
    d.text(32, 28, "TRUSTPROXY: 1 · SAFE", size=EYEBROW + 1, color=MUTED, spacing="0.14em")
    row(d, 40, 88, [
        ("Visitor", ["203.0.113.7"], 188, "input"),
        ("Proxy · 10.77.0.2", ["adds X-Forwarded-For"], 188, "backend"),
        ("App", ["trusts ONE proxy"], 188, "backend"),
        ("Log line", ["ip = 203.0.113.7"], 188, "store"),
    ])
    d.text(32, 172, "TRUSTPROXY: TRUE · UNSAFE", size=EYEBROW + 1, color=ACCENT, spacing="0.14em")
    row(d, 184, 88, [
        ("Attacker", ["sends a fake XFF"], 188, "security"),
        ("Proxy · 10.77.0.2", ["appends real address"], 188, "backend"),
        ("App", ["believes whole header"], 188, "backend"),
        ("Log line", ["ip = made-up address"], 188, "focal"),
    ])
    d.callout(480, 316, "With no X-Forwarded-For at all, every line shows the proxy, 10.77.0.2.", anchor="middle")
    return d


# Notes pages -----------------------------------------------------------------
@diagram
def sqli_anatomy():
    d = D("sqli-anatomy", "How ' OR 1=1 -- rewrites a query",
          "The query the database receives: the developer's SQL, then the attacker's quote ending the string, OR 1=1 making the condition always true, and a comment hiding the rest.",
          "Annotated query", 268)
    d.eyebrow_text(32, 28, "The query the database receives")
    segs = [(32, 448, ["...WHERE department_id = 10", "AND surname LIKE '%"], "backend"),
            (448, 528, ["'"], "input"), (528, 712, ["OR 1=1"], "input"), (712, 928, ["-- %'"], "input")]
    caps = [("the developer's SQL", None), ("quote", "ends the string"),
            ("OR 1=1", "always true"), ("comment", "hides the rest")]
    for (x0, x1, lines, kind), (c1, c2) in zip(segs, caps):
        fill = "#ffffff" if kind == "backend" else "rgba(191,69,32,0.06)"
        stroke = INK if kind == "backend" else ACCENT
        d.raw(f'<rect x="{x0}" y="44" width="{x1 - x0}" height="64" fill="{fill}" stroke="{stroke}"/>', layer="nodes")
        for i, ln in enumerate(lines):
            yy = 80 if len(lines) == 1 else 72 + i * 18
            d.text((x0 + x1) / 2, yy, ln, size=13, color=INK, anchor="middle", spacing="0.18em" if "--" in ln else None)
        d.text((x0 + x1) / 2, 136, c1, size=13, color=INK if kind == "backend" else ACCENT, font=SANS, anchor="middle", weight="600")
        if c2:
            d.text((x0 + x1) / 2, 156, c2, anchor="middle")
    d.raw(f'<path d="M448,176 L448,184 L928,184 L928,176" fill="none" stroke="{ACCENT}" stroke-width="1.2"/>', layer="under")
    d.text(688, 204, "the attacker's input:  ' OR 1=1 --", color=ACCENT, anchor="middle", spacing="0.12em")
    d.callout(480, 248, "AND binds before OR, so the department filter no longer applies.", anchor="middle")
    return d


@diagram
def client_bypass():
    d = D("client-bypass", "The server decides",
          "A normal user passes through the browser's checks, but developer tools, the console, curl or fetch, and an intercepting proxy all reach the server without them, so only the server's checks count.",
          "Architecture", 476)
    d.node(32, 24, 240, 72, "Normal user", ["fills in the form"], kind="input")
    d.node(352, 24, 256, 72, "Browser checks", ["HTML max=\"2\" · JS check"], kind="optional")
    d.node(704, 24, 224, 424, "Server decides", ["allowlist: digits,", "1 to 4, sent once;", "prices from its", "own records"], kind="focal")
    d.line(272, 60, 351, 60)
    d.line(608, 60, 703, 60)
    d.eyebrow_text(32, 128, "Routes that skip the browser checks")
    routes = [("Developer tools", "delete max, disable JS"), ("Console form.submit()", "page checks never run"),
              ("curl or fetch", "no form at all"), ("Intercepting proxy", "edits the sent request")]
    for i, (n, sub) in enumerate(routes):
        y = 144 + i * 80
        d.node(32, y, 240, 64, n, [sub], kind="security")
        d.line(272, y + 32, 703, y + 32, dashed=True)
    return d


@diagram
def detector_evolution():
    d = D("detector-evolution", "Improving a detector, one measured step at a time",
          "Week 11 detector: a plain failure count catches attackers but raises false alarms; a time window, then a distinct-account count, removes them; checking for a later success shows who got in.",
          "Steps", 228)
    row(d, 32, 120, [
        ("Count failures", ["≥ 10 per source", "catches attackers", "2 false alarms"], 200, "backend"),
        ("+ Time window", ["rate, not total", "office and job", "still flagged"], 200, "backend"),
        ("+ Distinct accounts", ["≥ 3 accounts: spray", "2× threshold: guess", "0 false alarms"], 200, "focal"),
        ("+ Then a success?", ["failures followed", "by a login:", "who got in"], 200, "backend"),
    ], gap=32)
    d.callout(480, 204, "Each change is measured against known answers: misses and false alarms.", anchor="middle")
    return d


@diagram
def yara_family():
    d = D("yara-family", "The Tarn family rule",
          "Week 12 lab: a naive text rule matched a report and was not used; a hex marker rule, an imports rule and a packed-sample rule are combined with OR into one family rule that catches all four samples.",
          "Tree", 424)
    d.node(32, 24, 360, 72, "Ex1_Naive", ["\"TARN\" text → matched a report"], kind="optional")
    d.node(32, 112, 360, 72, "Ex2_Marker", ["hex marker + MZ + size · 3 files"])
    d.node(32, 200, 360, 72, "Ex3_Imports", ["three pe imports · 3 files"])
    d.node(32, 288, 360, 72, "Ex4_Packed", ["few imports + entropy > 7.5"])
    d.node(600, 188, 328, 96, "Ex5_Family", ["Ex2 or Ex3 or Ex4", "all 4 samples, no goodware"], kind="focal")
    d.elbow([(392, 148), (496, 148), (496, 212), (599, 212)])
    d.line(392, 236, 599, 236, color=ACCENT)
    d.elbow([(392, 324), (496, 324), (496, 260), (599, 260)])
    d.callout(480, 404, "Small named rules, combined, outlive one rule fitted to a single sample.", anchor="middle")
    return d


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[1:])
    for fn in ALL:
        dg = fn()
        if only and dg.slug not in only:
            continue
        with open(os.path.join(OUT, dg.slug + ".html"), "w") as f:
            f.write(dg.html())
        print(dg.slug)
