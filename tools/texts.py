# Approved page texts for riftseal.com. English. Marker format: see build.py render_prose.

NAV = [
    ("The problem", "problem.html"),
    ("How it works", "how-it-works.html"),
    ("What it proves", "what-it-proves.html"),
    ("Check a receipt", "check.html"),
    ("Who it is for", "index.html#who"),
    ("Get it", "get-it.html"),
]

FOOTER = [
    ("For auditors", "auditors.html"),
    ("For engineering teams", "teams.html"),
    ("For platform teams", "platform.html"),
    ("Keys", "keys.html"),
    ("Security", "security.html"),
    ("Documentation on GitHub", "https://github.com/coderifts/riftseal"),
    ("npm: riftseal", "https://www.npmjs.com/package/riftseal"),
    ("CodeRifts", "https://coderifts.com/"),
]

RECEIPT = {
    "proves": "decision",
    "sub": "coderifts/demo, merge of 2026-12-11",
    "rows": [
        ("identifier", "0c939fc9b7b24b11ce36f0516c3f0e35", "Names this one receipt; the file on the public branch carries the same name."),
        ("approved by", "2 of 2 credentials, key_class B", "The mandate requires 2 of 2 approver credentials and both signed this rendering; key_class B is a software authenticator in the MIP, which is what the demo deployment runs."),
        ("rendered by", "git/3, display digest d36a42b3…", "The approver signed the digest of a plain-text rendering produced by the git translator version 3 (translator digest f3e7a5d8…), not the agent's own summary; the text is on the check page."),
        ("merged commit", "41a376cb…", "The commit the software observed on the target branch after the merge."),
        ("observed via", "merge_group_destroyed", "The platform event the software observed; the software observed the merge, it did not perform it."),
        ("receipt_seq", "1, previous 4747e6b0…", "This receipt's position in the chain and the digest of the previous one."),
        ("proves_ceiling", "decision_observe", "The strongest claim this receipt supports, derived by the verifier from the receipt's enforcement field: the approval and the observed outcome, not that the platform could not have merged otherwise."),
        ("log_completeness", "unproven", "Whether every change has a receipt is a separate claim; it is reported as unproven until an anchored log exists."),
        ("signers", "issuer, executor, countersigner: SIGNATURE_VALID", "Each of the three signing keys is checked on its own; a bad byte in one signature changes that signer's verdict and the receipt's."),
        ("as of", "2026-12-11 13:20:45 UTC, source nts", "The instant the verifier evaluated key and mandate status at (unix 1796995245). The clock_source field reads nts. This receipt was written by release 0.1.0, where the GitHub path took the time from the deployment's own clock and wrote a fixed time_error_bound of 120 milliseconds. Since release 0.1.1 the path reads two NTS-authenticated network time sources (RFC 8915), and the bound is computed from the samples."),
        ("inputs", "10 digests", "The ten elements the verifier read and hashed: permit, policy, mandate, mandate history, receipt, key register, writer baseline, countersignature, revocation snapshot, key-status snapshot."),
        ("verifier", "SIGNATURE_VALID, exit 0", "The verdict of the offline verifier run with the operator's published keys, and its exit code."),
    ],
    "caption": "A real receipt of the demo deployment, as the verifier reads it. Move the pointer or focus any field to read what it proves.",
}

HOME = {
    "title": "RiftSeal",
    "desc": "A signed receipt for each approved change from a coding agent, verifiable offline with the operator's published keys.",
    "h1": "A signed receipt for each approved change from a coding agent",
    "lead": "The agent opens a pull request, a person approves the exact content with a key of their own, and the operator's software runs the required check and signs a receipt after it observes GitHub merge the change.",
    "facts": [
        "Verify a receipt offline with one command and the operator's published keys.",
        "One receipt cannot rule out other merge paths or missing receipts.",
        "Runs on the operator's machines. Apache-2.0. Nothing hosted by the vendor.",
    ],
    "cta": [
        ("Verify the public receipt", "check.html"),
        ("For auditors", "auditors.html"),
        ("How it works", "how-it-works.html"),
    ],
    "steps_h": "Three steps, one door",
    "steps": [
        ("The agent asks, it does not act", "The agent holds no credential of its own. For each pull request it asks the operator's issuer for a short-lived token, narrowed to one repository, and gives it back when it is done."),
        ("A person approves the exact content", "The change is rendered into plain text and shown to the approver, who signs it with a key named in the mandate. The approval is bound to that content and can be used once."),
        ("The merge gets a receipt", "The required check passes only with a matching approval; without one the check does not pass and GitHub does not merge. The operator's software observes the merge and writes a signed receipt, chained to the previous one and published where anyone can fetch it."),
    ],
    "who_h": "Who it is for",
    "who": [
        ("Auditors and compliance", "I need to decide whether I can rely on this as change-management evidence.", "auditors.html"),
        ("Teams running coding agents", "I want to send a customer something they can check, not a description.", "teams.html"),
        ("Platform and security", "My bot token can merge anything it can reach, approved or not.", "platform.html"),
    ],
    "honest_h": "It says what it does not prove",
    "honest": [
        "Each receipt carries its own ceiling, the strongest claim its evidence supports. On GitHub the software observes the merge rather than performing it, so the ceiling is `decision`: a named credential approved this exact content, as rendered, and the runtime saw the merge. The receipt does not claim that GitHub could not have merged otherwise.",
        "One receipt is evidence about itself. Whether every change has one is a separate question, and the verifier answers it separately: `log_completeness unproven` until an anchored log is published.",
        "The full list is on [What it proves](what-it-proves.html).",
    ],
    "check_h": "Check one now",
    "check_cmd": "npm install -g riftseal\ncurl -sSfL -o bundle.cbor https://raw.githubusercontent.com/coderifts/demo-permits/refs/heads/coderifts/receipts/receipts/0c939fc9b7b24b11ce36f0516c3f0e35/bundle.cbor\ncurl -sSfL -o pin.json https://raw.githubusercontent.com/coderifts/demo-permits/refs/heads/main/riftseal-base-2-pin.json\nriftseal-verify --bundle-file bundle.cbor --pin pin.json",
    "check_out": [
        "<span class=\"verdict\">exit 0</span> &nbsp; receipt_verdict <span class=\"verdict\">SIGNATURE_VALID</span> &nbsp; proves decision &nbsp; ceiling decision_observe",
        "Latest public receipt: 0c939fc9, pull request #62 of coderifts/demo, merged 11 December 2026.",
        "Needs Node.js 22 or later since release 0.2.1. No account, no network call to us. <a href=\"check.html\">Read the output field by field.</a>",
    ],
}

PAGES = [
{
"file": "problem.html", "title": "The problem", "desc": "Where the gap is when a coding agent's work takes effect, and what is missing to close it.",
"next": "Next: [How it works](how-it-works.html).",
"text": """
# The problem

> Coding agents now do work that used to need a person at the keyboard: they open pull requests, change configuration, run migrations, call internal APIs. Most of this is useful. The part that is not under control is the moment the work leaves the agent and takes effect somewhere real: a merge lands on the main branch, a row is deleted, a payment endpoint is called.

Call that moment an effect. Everything before it is a draft and can be thrown away. Everything after it has consequences.

## Where the gap is

Teams already have two kinds of control around an agent, and neither of them covers the effect itself.

The first is the agent's own judgement: a system prompt, a policy file, a tool allow-list. These shape what the agent tries to do. They do not stop it from doing something else, because they run inside the same process that is being controlled, and a prompt injected through a web page or a dependency runs there too.

The second is the platform's own controls: branch protection, required reviews, role permissions. These are real, but they were designed for people. A required review is satisfied by a click. An agent's credential is usually a bot account or a token with standing permissions, and anything that gets hold of that token can do everything the token can do, for as long as it lives.

Between "the agent meant well" and "the platform let it through" there is a gap: nobody signed off on this exact change, in this exact form, before it took effect, in a way that can be checked afterwards by someone who was not there.

## The usual answers

Logs. The platform logs the merge; the agent framework logs its tool calls. Both logs are written by the systems whose behaviour is in question, and both can be edited by whoever administers them. A log entry that says "approved" is a claim, not evidence.

Human in the loop. Someone watches the agent and clicks approve. This works for a handful of changes a day. It does not survive contact with a team of agents, and the approval it produces is a click in a UI, with no record of what the approver actually saw.

Narrow tokens. Give the agent a token that can only do one thing. This helps, and it is still a standing credential: it is valid whether or not anyone approved the current change.

## What is missing

Three things, together.

A single door. The effect should be possible only through a path that requires an approval, so that a change without one does not take effect at all. On a hosted platform, that door is the platform's own required check and merge queue, configured so that nothing bypasses them.

An approval tied to the exact content. Not "this agent may merge", but "this content, with this digest, may take effect once". A one-time, signed approval (a Permit) is consumed by the effect and cannot be reused for a different change.

Evidence that outlives the moment. A signed receipt, written when the effect happens, that records what was approved, by which key, under which rules, and what was observed. It can be checked later, offline, by an auditor or a customer, with the operator's published keys, without contacting the vendor or the operator.

The rest of this site explains how these three parts fit together, what the resulting receipt proves and what it does not, and how to check one yourself.
"""},
{
"file": "how-it-works.html", "title": "How it works", "desc": "The nine steps from an agent's request to a verifiable receipt, all on your side.",
"next": "Next: [What a receipt proves, and what it does not](what-it-proves.html).",
"text": """
# How it works

> Everything described here runs on your side. The vendor hosts nothing in the path: no approval server, no key service, no log. What you install is software, and what you publish is receipts.

### 1. One place to approve

You set up an issuer: a small service on a machine you control. It holds the mandate, a document signed by the owner's key that names who may approve, with which credentials, for which repositories and which workloads. The mandate is the rulebook; nothing in the system can widen it except a new mandate signed by the same owner key.

### 2. The agent asks, it does not act

A coding agent working under this setup has no GitHub credential of its own. When it wants to open a pull request, it asks the issuer. The issuer hands it a short-lived installation token, narrowed to the one repository and to a workload the mandate allows, and the agent uses that to push the branch and open the pull request. The token expires on its own, and the agent revokes it on a failure too.

### 3. The change is rendered for a person

The issuer reads the pull request as GitHub holds it and produces a rendering: a human-readable description of exactly what will change, built by a translator whose version and digest are recorded. This is the text the approver sees. It is not the agent's summary of its own work.

### 4. A person approves the exact content

The approver signs the rendering with a credential named in the mandate. In the solo profile that credential is a hardware security key with its own PIN; in a team profile it can be a key held by another person on another machine. The approval is bound to a digest of the content, so it applies to this pull request at this commit and to nothing else.

### 5. A one-time approval is issued

From a valid approval the issuer produces a one-time, signed approval (a Permit). It names the content digest, the approving credential, the time window, and the rules that applied. It can be consumed once. A different commit, a rebased branch, or a second attempt needs a new one.

### 6. The door is the required check

On GitHub the only door is the required status check plus the merge queue. Your deployment runs that check. For each head in the queue it looks for a Permit that matches the exact tree being merged; if there is none, or the base has moved since the approval, the check fails and GitHub does not merge. Zero bypass actors and a merge queue of one are part of the setup, and the rulesets that enforce this are written and measured by the installer.

### 7. The effect is observed and a receipt is written

When GitHub performs the merge, your deployment observes the outcome: the commit that landed, the time, the configuration that was in force. It writes a receipt that binds the Permit, the observation, the mandate and policy digests, and the rendering digest together, signs it with the executor key, and chains it to the previous receipt. On the GitHub path the receipt's ceiling is decision: it proves what was approved and what was observed, not that GitHub could not have merged otherwise.

### 8. The evidence is published where you can reach it

Each receipt is published as a bundle on a second branch of the Permit repository, append-only, one file per receipt. The bundle holds everything a verifier needs: the receipt, the consumed Permit, the mandate and policy, the key register, the revocation and key-status snapshots, a countersignature, and the pin naming the published keys to trust.

### 9. Anyone can check it, offline

A verifier takes a bundle and a pin and returns a verdict with reasons. It needs no network access and asks nothing of the vendor or of the operator; the operator's published keys are enough. Two independent implementations exist, in JavaScript and in Python, and both are held to the same conformance vectors.

## What this does not change

Your code review stays your code review. Your tests stay your tests. The system adds one thing: the required check passes only once a person has approved that exact content, and afterwards there is evidence of it that does not depend on trusting the agent, the platform's log, or us.
"""},
{
"file": "what-it-proves.html", "title": "What a receipt proves", "desc": "The three ceilings of a receipt, what the GitHub path proves today, and what no receipt proves.",
"next": "Next: [Check a receipt yourself, in one command](check.html).",
"text": """
# What a receipt proves, and what it does not

> A receipt is a small signed file. It is written when the software observes an approved change take effect, and it records what was approved, by which key, under which rules, and what was observed afterwards. Anyone who holds the receipt and the operator's published keys can check it, offline, without contacting the vendor or the operator.

That last sentence is the whole point, so it is worth being exact about what "check it" means.

## An analogy first

Think of an order form and a delivery note.

The order form says what was asked for. The signature on it says who approved the order. The delivery note says what arrived at the door, and when. None of these pieces of paper proves that the goods inside the box are what the label says; for that you open the box.

A receipt works the same way, and it is honest about which of these three things it covers. Each receipt carries a field that names its ceiling: the highest claim the evidence in it can support. The verifier reads that field and never reports more than it.

## The three ceilings

request. The receipt proves that a specific change was asked for, in the exact form it was asked for, and that this request was bound to a one-time, signed approval (a Permit). The request cannot be swapped for another one after the fact, because the approval is tied to a digest of the exact content.

decision. The receipt proves, in addition, that a named key approved that exact content, after a rendering of it was shown. A rendering is the human-readable form of the change that the approver actually saw. The receipt carries the digest of that rendering, so later nobody can claim a different text was on the screen.

Since release 0.2.0 a Permit records how it was decided, in its decision field: human or auto. The verifier of release 0.2.0 lets the receipt of an automatic Permit prove at most decision, under the ceiling decision_auto, because the request the Permit was issued for is not in the bundle. On the hosted GitHub path of release 0.2.0 the mandate the provisioning signs allows no automatic Permit, so the Permits of that path are human.

transition. The receipt proves, in addition, that the change really took effect on the target, in the approved form. This ceiling is only reachable where the target itself is under the operator's control, for example a git server the operator runs. On a hosted platform such as GitHub, the software is not the server; it observes the outcome and records what it observed, and the ceiling stays at decision.

## What a receipt proves on the GitHub path today

The receipt proves that the pull request content was approved as rendered, by the key named in the mandate, inside the rules that were in force, and that the runtime then observed the merge and recorded the commit it saw. The verifier's output for such a receipt reads: signature valid, proves decision, ceiling decision_observe.

## What it does not prove

It does not prove that the merge could not have happened without the approval. GitHub performs the merge; the required check and the merge queue are GitHub's mechanisms, configured by the operator, and the receipt records that configuration as it was read at the time, not as a guarantee.

It does not prove that every change has a receipt. A single receipt is evidence about itself. Whether the record is complete is a separate question, and the verifier says so in a separate field: log completeness is reported as unproven unless an anchored log is present.

Since release 0.2.0 a pin can carry an optional receipt_chain_head element: the receipt_seq and the digest of one receipt of the chain. The verifier of release 0.2.0 then places each receipt against it and reports the relation at_head, below_head or beyond_head with the membership proven or unproven; a receipt with the head's receipt_seq and a different digest is E_RECEIPT_CHAIN_HEAD, and the bundle is invalid. Log completeness stays a separate field. A verifier from before release 0.2.0 does not read the element, and its output does not show it.

It does not name a person. The receipt names a credential, the key that signed the approval, and the mandate names which credentials were allowed. Who held the key is a fact about the operator's enrollment process, kept by the operator, not something the receipt can see.

It does not prove its own creation time. The receipt is written after the merge it records; the approval is the earlier act, and the required check is what ties the two in order. The time inside a receipt written by release 0.1.0 on the GitHub path is the deployment's own clock with a fixed error bound of 120 milliseconds. Since release 0.1.1 the path reads two independent NTS-authenticated network time sources, as the profile requires, and writes no receipt when it cannot read them. The keys that signed it are the operator's. Since release 0.2.0 a deployment that names a timestamp authority gets an RFC 3161 timestamp over each receipt's signature before the receipt is written; without one, as in release 0.1.2, the independent evidence of when the receipt was written is the platform's own check-run and merge timestamps. An anchored log and the verification of the timestamp authority's certificate chain are not in release 0.2.1, and no claim is made about them.

It does not prove the change was good. A receipt is evidence that a decision was taken as described. Whether the decision was right is what review, tests and auditors are for.

We list these limits so you can decide which conclusions the receipt supports and which need other evidence.

## Why the ceiling is written into the receipt

Most audit evidence fails in a quiet way: a screenshot of a dashboard, a log line, an approval comment on a pull request. Each of these can be produced after the fact, by the system that is being audited, and each implies more than it shows. A receipt is built the other way around. The claim is signed together with its own limit, so the strongest statement an auditor can make from it is exactly the statement the evidence supports, and nothing in the file lets a later reader inflate it.

## What you get with a receipt

A receipt never travels alone. It is published as a bundle: the receipt, the approval it consumed, the mandate and policy that were in force, the key register, the revocation and key-status snapshots, a countersignature, and the pin that names which published keys to trust. The verifier takes the bundle and the pin and returns a verdict with reasons. Two independent verifier implementations exist, in JavaScript and in Python, and both read the same conformance vectors.

The next page shows how to run that check yourself, on a receipt from a live deployment, in one command.
"""},
{
"file": "check.html", "title": "Check a receipt yourself", "desc": "Verify a real receipt of the demo deployment on your own machine, in one command, and read the verdict field by field.",
"next": "Next: [Who it is for](auditors.html).",
"text": """
# Check a receipt yourself, in one command

> This page walks through a real receipt from a live deployment: the one that recorded a merge into coderifts/demo on 11 December 2026. You will download the receipt bundle, download the operator's published keys, and run the verifier. Nothing in the process talks to us, and nothing needs an account.

You need Node.js 22 or later: since release 0.2.1 the package requires it. Release 0.2.0 was the last release whose test suite ran on Node 20, and Node 20 has been end of life since 2026-04-30 according to the Node.js release table (https://github.com/nodejs/Release).

## 1. Install the verifier

    npm install -g riftseal

This installs one command, riftseal-verify. It is the same verifier that the conformance suite runs; it has no network code and no telemetry.

Since release 0.2.0 the software writes its objects with the profile's table version 1.2av. A verifier of release 0.1.2 reads such an object as UNKNOWN_PROFILE_VERSION and exits 2, so a receipt written by release 0.2.0 or later needs a verifier of release 0.2.0 or later.

## 2. Download the bundle

Receipts of this deployment are published on an append-only branch of the repository that also holds its approvals, one bundle per receipt:

    curl -sSfL -o bundle.cbor https://raw.githubusercontent.com/coderifts/demo-permits/refs/heads/coderifts/receipts/receipts/0c939fc9b7b24b11ce36f0516c3f0e35/bundle.cbor

The file is a single CBOR map of eleven named elements: nine signed elements (the receipt, the consumed approval, the mandate and policy that were in force, the key register, the writer baseline, the revocation and key-status snapshots, and a countersignature) plus the pin and the time reference. You can list the branch yourself at github.com/coderifts/demo-permits, branch coderifts/receipts.

## 3. Download the operator's published keys

    curl -sSfL -o pin.json https://raw.githubusercontent.com/coderifts/demo-permits/refs/heads/main/riftseal-base-2-pin.json

The pin names the keys that a reader should trust for this deployment: the owner key, the issuer key and the recovery key, plus the signed mandate history. Its SHA-256 is 91484ce4325eb6aae5567935ca23f8d2830d723355c6dd8ca62910aeec57377b; the owner key fingerprint is 6ae650f638f97ac5499f7c146f2eb85ed3f03501205290fca0e5302f7912be33. If you want to compare them with a second source, both are also printed on this site's [keys page](keys.html).

The bundle carries its own copy of the pin. The verifier ignores that copy when you pass yours, and says so on the first line of its output; a bundle that only agrees with itself is not evidence.

## 4. Run the verifier

    riftseal-verify --bundle-file bundle.cbor --pin pin.json

Exit code 0 means VALID. The first line, on stderr, reports which pin decided:

    riftseal-verify: pin: configured, sha256 91484ce4...; bundle pin sha256 91484ce4...; compared: same trust-root keys

The verdict, on stdout, is one JSON object. These are the fields that matter, with the values this receipt produces:

| receipt_verdict | SIGNATURE_VALID
| signers | issuer, executor and countersigner: SIGNATURE_VALID
| proves | decision
| proves_ceiling | decision_observe
| countersign | valid
| log_completeness | unproven
| as_of | 1796995245, source nts
| mip_version | riftseal-mip/1.0

## 5. Reading the verdict

receipt_verdict SIGNATURE_VALID. Every signature in the bundle checks out against the keys in your pin, and none of those keys was revoked or retired at the time of signing, according to the snapshots in the bundle.

proves decision. The evidence supports the claim that a named credential approved this exact content, as rendered, under the mandate and policy in the bundle, and that the runtime then observed the merge. It does not support more than that, and the next field says why. The approving credential of this demo deployment is a software authenticator, and the receipt says so; the solo profile specifies a hardware security key for production use.

proves_ceiling decision_observe. On the GitHub path the software observes the merge rather than performing it, so the strongest claim any receipt from this path can carry is the decision plus the observation. A receipt from a path where the operator runs the server itself can reach the transition ceiling; this one cannot, and it says so.

countersign valid. A second key, independent of the executor, countersigned the receipt after it was written.

log_completeness unproven. This receipt is evidence about itself. It does not prove that every merge in the repository has a receipt. That claim needs an anchored log, which this deployment does not publish yet; the verifier reports the gap rather than assuming it away.

as_of, source nts. The time the verifier used for key and mandate status, recorded in the bundle. The source field reads nts. In a receipt written by release 0.1.0 on the GitHub path the value came from the deployment's own clock with a 120 millisecond error bound, a constant written into the field, not a measurement: the receipt records the host's instant and is wrong about the source. Since release 0.1.1 the field is true: the time is a reading of two NTS-authenticated sources, with the bound computed from the samples.

## What the approver signed

The approver did not sign the pull request or a commit; they signed the digest of this text, 432 bytes, produced by the git translator (git/3) from the change itself. On 16 December 2026 the text was rebuilt from the repository data of pull request #62 with the translator in the published source, and its digest, d36a42b336ea81455a5904f99f32415ac79e575dbc8779a3d1e760785675f7a8, is the one in both approvals of the Permit and in the receipt. The text is shown byte for byte, including its arrow and its warning line.

    blast radius: 1 file, 1 hunk, 0 tables, 1 host; binding 1/1 request MUTATE, none, atomic_on_write
      translator: git/3 (F1)
      bidi and invisible characters: 0 in 0 lines, files: none
      git: repository 1165584277, refs/heads/main
      parent b68dd7118aa0d8c44b7ce0d2de40ec1283331a67 → tree sha256 e005739970d3f9b656846d2b8aa3cb5bd90d625bd3bea022deb054d586ea35c0
      changed paths: 1
      modified: riftseal-selftest.txt
    ! TCB: irreversible

The rendering names the repository, the parent commit and the hash of the whole tree after the change, and lists the changed paths; it does not show the diff lines. That is the translator's level (F1): the approval is bound to the exact tree, and a reviewer who wants the diff reads it in the pull request before approving.

## The verifier's full output

Everything the verifier printed for this receipt on 14 December 2026, 1650 bytes on one line, shown here with line breaks only. The ten inputs are the elements it read and hashed; `solo` names the profile of the deployment and the substitute control it declares; the two `_evaluation` fields say that key status and mandate status were checked, not assumed.

    {
      "as_of": {
        "source": "nts",
        "value": 1796995245
      },
      "countersign": "valid",
      "inputs": [
        {
          "digest": "ovsdSK-u8bvwxfMVL5PFs2s-c4T2EwUf6JPOTIwchBI",
          "typ": "application/vnd.riftseal.countersignature.v1+cwt"
        },
        {
          "digest": "8KLlq1RkxC8MeDLzfU3k3Y6B2zuPNbAXAzDhwqDsW3U",
          "typ": "application/vnd.riftseal.key-register.v1+cwt"
        },
        {
          "digest": "kRwVtfWmJ28pi4e-6vT0SJ3kE8pH-ca6iFJP-UP-Prs",
          "typ": "application/vnd.riftseal.key-status-snapshot.v1+cwt"
        },
        {
          "digest": "1_OL7rPgqzbqYHM4Wt5HgVo9hZvvWCPyEpHNvV5f3XQ",
          "typ": "application/vnd.riftseal.mandate-history.v1+cwt"
        },
        {
          "digest": "sOFoFx-b08SO5SgPzgqq1To9C_9c-tVwfPHSAke1BLc",
          "typ": "application/vnd.riftseal.mandate.v1+cwt"
        },
        {
          "digest": "BA-hfEYKEQMpVA2gehUu5LJmFXa4H2sN_6UVfQxpSh4",
          "typ": "application/vnd.riftseal.permit.v1+cwt"
        },
        {
          "digest": "QRXoyPSkxj_iNMjzTMxVbkCZzXPUAiw0fo6S-akyVAA",
          "typ": "application/vnd.riftseal.policy.v1+cwt"
        },
        {
          "digest": "Nu8pIYGA_2mUJG1f9uSt3QxLX1FZQ2z8hUGYgnbNxkM",
          "typ": "application/vnd.riftseal.receipt.v1+cwt"
        },
        {
          "digest": "gI8icjIBtwTb8leA8r7zv4zx6xupti71WT9EdOtyAcs",
          "typ": "application/vnd.riftseal.revocation-snapshot.v1+cwt"
        },
        {
          "digest": "gf9Z2hOYtbm-uPOmkQc_rSDnt5u0iw8Z5Ls9tTAvE0Y",
          "typ": "application/vnd.riftseal.writer-baseline.v1+cwt"
        }
      ],
      "key_status_evaluation": "evaluated",
      "log_completeness": "unproven",
      "mandate_status_evaluation": "evaluated",
      "mip_version": "riftseal-mip/1.0",
      "proves": "decision",
      "proves_ceiling": "decision_observe",
      "receipt_verdict": "SIGNATURE_VALID",
      "signers": {
        "countersigner": "SIGNATURE_VALID",
        "executor": "SIGNATURE_VALID",
        "issuer": "SIGNATURE_VALID"
      },
      "solo": {
        "credential_id": "KTIwIou9JrM7mV6TEBrIOQ",
        "profile": "solo",
        "substitutes": [
          "sampling"
        ]
      },
      "verifier_version": "riftseal-verify/0.1.0"
    }

## 6. Try to break it

Flip one byte of bundle.cbor and run the verifier again. We did, on 14 December 2026, at five positions found with the bundle's own decoder:

| the first byte (the map header) | exit 2, no verdict: not deterministic CBOR
| a byte of the receipt's signature | exit 1, SIGNATURE_OR_PERMIT_INVALID
| the last byte of the receipt payload (a writer count, 0 to 1) | exit 2, MALFORMED: a claim the receipt makes is no longer backed
| the last byte of the file (the key-status snapshot) | exit 1, UNKNOWN_KEY_STATUS
| a byte of the pin.json inside the bundle | exit 0, SIGNATURE_VALID

The last row is deliberate, and it is the point of step 3: under your --pin the bundle's own copy of the pin decides nothing, so changing it changes no verdict; only the stderr line changes, to "other trust-root keys". A bundle cannot vouch for itself, and the verifier does not let it.

Then run the verifier against the oldest receipt on the same branch, 16a8122a3b843e6556f78bd2769f580b, with this pin: the exit code is 1 and the verdict is UNKNOWN_KEY_STATUS, because that receipt was written by an earlier deployment with different keys. The pin decides what counts as a trusted key, and a receipt signed by keys the pin does not name is not accepted, however well formed it is.

## 7. What you have just done

You verified, on your own machine, that a specific change to a public repository (pull request #62 of coderifts/demo) was approved by a named credential as rendered, that the operator's software recorded that approval as consumed and then observed GitHub merge it; and you did it without asking the vendor or the operator anything. Everything you needed was published in advance and signed. That is what a receipt is for.
"""},
{
"file": "teams.html", "title": "For teams running coding agents", "desc": "What a team running coding agents on GitHub gets, and what it does not.",
"next": "Also: [For auditors and compliance teams](auditors.html) and [For platform and security teams](platform.html).",
"text": """
# For teams running coding agents on GitHub

> When a customer asks how your coding agent's changes get approved, you can send a receipt they verify themselves instead of describing your branch protection.

## The question you get asked

It arrives in a security questionnaire, in a contract, or after an incident: how are the agent's changes to production approved, and how do you show it? Agents open pull requests all day. You already have branch protection, required checks and a review rule, and you may be trying a platform approval product that decides which pull requests still need a person. What you do not have is a record of those decisions that would survive the platform: something you could hand to a customer, an auditor or your future self that says, without logging into GitHub, that this exact change was approved by this credential, as rendered, and that the required check passed on that approval.

## What you get

A signed receipt for each approved agent-written change GitHub merges, written by software you run, checkable by anyone with one command and your published keys. In practice:

The agent keeps no GitHub credential. It asks your issuer for a short-lived installation token narrowed to one repository and one workload, uses it to open the pull request, and revokes it on failure.

The change is rendered before anyone approves it: the approver signs the digest of a human-readable rendering, so the approval is bound to this content at this commit and to nothing else. A rebase, a new commit or a second attempt needs a new approval.

The merge goes through one door: the required check that your deployment runs, with a merge queue of one and no bypass actors, written and measured by the installer. The check looks for a one-time, signed approval (a Permit) that matches the exact tree being merged. Without a match the check does not pass, and GitHub does not merge.

The receipt is written when the merge is observed, chained to the previous receipt, and published as a bundle on an append-only branch of your Permit repository. It carries the approval, the mandate and policy that were in force, the key register and the snapshots the verifier needs. It names what it proves and, in the same field, what it does not.

Any agent. The gate does not know which model wrote the pull request, and nothing in the approval depends on it. Codex, Cursor, Gemini, OpenCode, a script of your own: the path is the same.

A real one: the public receipt 0c939fc9 records pull request #62 of coderifts/demo, merged on 11 December 2026. The [check page](check.html) verifies it; the auditor and platform pages read the same file.

## What it replaces

- The bot account's standing token: the agent gets a one-hour token per request, narrowed to one repository, and revokes it.
- The approval click as the record: the approver signs a rendering of the exact change, and the receipt keeps the digest of what was on the screen.
- Searching Slack, pull request comments and CI logs after an incident to find out who approved what: one file per merge, in one place, verifiable.
- The platform's own history as the only copy: the receipts branch is yours and outlives the platform account.

## When you need it

- A customer security questionnaire or a contract that asks how agent changes to production are approved and evidenced.
- An incident review where the question is whether the merged content was the approved content.
- More than one agent and more than one person approving, where "who approved this" has to be answerable without trusting the agent's own log.
- A regulated customer or an auditor who will ask for the evidence, not for a description of the process.

## For the questionnaire

A paragraph you can copy, with the parts that are not true for your deployment changed:

~ We can provide a signed receipt for each approved change from our coding agent. It shows the approved content, the approving credential, the rules applied, and the merge our software observed. You can verify it offline with our published keys, without contacting us or the vendor. It does not identify a person, prove its own creation time, or rule out other merge paths. Coverage of other changes remains unproven.

## Gate on the price of undo, not on confidence

A merge into the main branch of a deployed service is not a one-click undo; a revert is a new change with its own blast radius. That is the class of effect this is built for. Low-risk changes that your tests cover and your tooling can restore do not need a person in the loop, and nothing here forces one on them. Put the approval where the undo is expensive.

## Beside a platform approval

If your platform offers an approval check, you can run it next to this one. The two do different jobs. The platform check decides who has to approve inside the platform and records that decision in the platform's own review and check history. This one records an approval that is bound to the content digest, signed by a credential outside the writing process, and verifiable without the platform. Today the receipt records what this software itself observed and the repository configuration it read; recording the conclusions of other checks alongside it is on the roadmap.

## What you do not get

Code review. It does not read your code or rate its risk; your reviewers and your tests do that.

Enforcement stronger than GitHub's. On the GitHub path the merge is GitHub's; the required check and the merge queue are what stop an unapproved merge, and the receipt records that configuration rather than guaranteeing it. The receipt's ceiling on this path is decision, and it says so.

Proof that every merge has a receipt. A receipt is evidence about itself. Completeness needs an anchored log, which this release does not publish yet; the verifier reports it as unproven.

A hosted service. Nothing runs at the vendor. The keys, the issuer and the receipts are yours.

We list these limits because you will test them anyway, and you should find them here first.

## First step

Install the verifier and [check the public receipt](check.html) of the demo deployment with the published pin; the verifier runs in under a minute, reading its output field by field takes about ten, and none of it needs an account. Then read the install guide in the [repository](https://github.com/coderifts/riftseal). A solo deployment on a laptop, with a software authenticator, is a measured path; the installer's preflight reports twelve lines and refuses to continue on a failing one. Hardware security keys for the approver are the specified setup for the solo profile and are enrolled after the first run.
"""},
{
"file": "auditors.html", "title": "For auditors and compliance teams", "desc": "What a receipt bundle gives an auditor, where it fits in DORA, NIS2, SOX, ISAE 3402 and the AI Act, and where it stops.",
"next": "Also: [For teams running coding agents](teams.html) and [For platform and security teams](platform.html).",
"text": """
# For auditors and compliance teams

> The evidence you receive for agent-written changes comes from the platform's own records; a receipt is a separate signed file, written by the operator's software, that you check yourself, offline, with the operator's published keys.

## The obligation you already have

The change-management rules did not change for agents; the population did. The texts you test against say:

DORA, Regulation 2022/2554, Article 9(4)(e), applicable since 17 January 2025: every ICT change is "recorded, tested, assessed, approved, implemented and verified in a controlled manner".

NIS2, Implementing Regulation 2024/2690 with the ENISA guidance of June 2025, section 6.4, lists as examples of evidence "a record describing the steps and the result of the change" and "evidence that these tools enforce the use of approved resources only and mandate documentation for each change".

SOX 404, PCAOB AS 2201 paragraph .B29: the auditor relies on automated controls only where "general controls over program changes" are "effective and continue to be tested".

ISAE 3402, A29 and A31: evidence of operation is required for each control unless "there is some automation that provides for the consistent operation of the controls", and some controls leave no evidence to test later.

None of these texts exempts a change because an agent wrote it. Every one of them asks you for the same thing: evidence that a specific change was approved by an authorized party before it took effect, that the approval was for that content, and that the record was not written afterwards.

## Why the evidence you are offered does not meet it

When the change population comes from coding agents, the evidence you receive today is produced inside the platform under audit, by accounts that may themselves be bots: a screenshot of a pull request, a review comment, a CI log, an export of the audit log. Each of these fails one of your three questions. The review comment is not bound to the content; a rebase or a new commit leaves the comment in place and changes what merged. The platform log is written and administered by the party you are auditing. The bot's standing token means the merge was possible whether or not anyone approved it. You can describe the process; you cannot evidence the decision.

## What a receipt bundle gives you

For each change that went through the gate, one file, bundle.cbor, that you can verify on your own machine with the operator's published keys. No account on the platform, no access to the operator's systems. The bundle holds:

- the receipt: what was approved (the content digest and the digest of the rendering the approver saw), by which credential, when, and what the software observed afterwards;
- the one-time approval it consumed, with the credential's signed assertion;
- the mandate and policy that were in force, signed by the owner key, naming which credentials may approve and for which repositories;
- the key register, the revocation and key-status snapshots as of signing, a countersignature by a second key, and the pin naming the trusted keys.

The verifier returns a verdict with reasons and a ceiling: the strongest claim this receipt supports. On the GitHub path the ceiling is decision. That means the bundle proves the approval and the observed outcome; it does not prove that the platform could not have merged without it. The receipt says this about itself, in a field the verifier reads.

Against your three questions: the approval is bound to the content digest and to the digest of the rendering the approver saw, so "for that content" is answered by the file itself. "Before it took effect" is answered by the required check, which consumes the approval and without which GitHub does not merge; the receipt carries the consumed approval and the observed merge, not a proof of its own creation time. "Not written afterwards" is the question the receipt answers least today: it is written after the merge by design, signed with the operator's keys, and the independent time evidence is the platform's check-run and merge timestamps; an anchored log is on the roadmap and is not claimed. Since release 0.2.0 a deployment that names a timestamp authority also carries a third party's RFC 3161 timestamp over each receipt's signature, taken before the receipt is written.

A real one: the public receipt 0c939fc9 records pull request #62 of coderifts/demo, merged on 11 December 2026. It is the file the [check page](check.html) verifies, and the same change the engineering and platform pages use.

## What it does not give you

A person's name. The receipt core carries no personal data; the mapping from credential to person is the operator's enrollment record, which you request from them as you would any access list.

Completeness. One receipt is evidence about itself. That every change has a receipt is a separate claim, and the verifier reports it as unproven until an anchored log is in place. Since release 0.2.0 the operator can name the head of the receipt chain in the pin, and the verifier then places each receipt at, below or beyond that head; log completeness stays a separate field.

Its own creation time. See above; without a timestamp authority, and in releases before 0.2.0, the platform's timestamps are the independent evidence of when the receipt was written; an anchored log and a verified timestamp chain are not in release 0.2.1.

Test results, risk assessments, rollback plans. Those live in the auditee's CI, review and runbooks. The receipt points at the change they belong to; it does not contain them.

Emergency changes. A break-glass approval merges without a receipt; the gap is documented in the profile and is on the roadmap.

Any statement of conformity. The receipt is evidence. Whether a control is effective is your conclusion.

## Verify one yourself

[The walkthrough on this site](check.html) takes a real receipt through the verifier on your own machine in under ten minutes, field by field, and then shows what happens when one byte of the file is changed or when a receipt signed by keys the pin does not name is presented. Run it before you read the mapping below; the mapping is only as good as what you saw the verifier do.

## Where it fits, and where it stops

The verdict for every framework we mapped is the same: the receipt complements the existing audit and fits into it; it replaces no audit and no report.

DORA, Article 9(4)(e), changes "recorded, tested, assessed, approved, implemented and verified in a controlled manner": recorded and approved are in the receipt, at credential level; implemented and verified are observed, not proven, on the GitHub path; tested and assessed stay in the auditee's CI and review records.

NIS2 implementing regulation 2024/2690 and the ENISA guidance, section 6.4: the guidance asks for "evidence that these tools enforce the use of approved resources only and mandate documentation for each change". The mandate's scope and the binding of each approval to one package are that mechanism, and every decision that passes the gate leaves a signed record. The "record of past change requests" item is covered for the change and the approval; the emergency reason is a closed code, the delay reason and the follow-up are outside.

SOX 404, PCAOB AS 2201 paragraph .B29, general controls over program changes: an authorization decision per change, signed and verifiable offline, with the writers of the protected branch measured at consumption. The baseline question, whether the automated control changed since the last test, is answered by the digests of the policy, the mandate and the rendering translator on the approval.

ISAE 3402, A29 and A31: A29 allows automation "that provides for the consistent operation of the controls" to stand in for repeated evidence of operation, and A31 names controls that leave no evidence to test later. The gate is that automation, and the receipt is the evidence those controls otherwise would not leave.

eIDAS and time: the receipt carries an instant with a stated error bound. In receipts written by release 0.1.0 on the GitHub path that instant is the deployment's own clock, not a network time source; since release 0.1.1 it is a reading of two NTS-authenticated network time sources, with the bound computed from the samples. An RFC 3161 timestamp can be attached, and today the verifier checks it against a key the operator pinned; certificate chain verification and qualified timestamps are on the roadmap, so no claim is made about them. Since release 0.2.0 the hosted GitHub path requests such a timestamp before it writes the receipt, when the operator names a timestamp authority; on that path it does not raise the receipt's proves value.

AI Act, Regulation 2024/1689, Articles 12 and 14, applicable to Annex III high-risk systems from 2 December 2027: establish first whether a high-risk AI system is in scope at all; a coding agent changing software usually is not. Where it is, the human approval over a rendering is a built-in oversight measure and is logged automatically; the receipt is the log of the gate's own decisions, not of the whole AI system, and it identifies the approver by credential, not by name.

## How it fits a control test

Per assertion, for a change-management control over agent-written code: approved, yes, at credential level and bound to content; recorded, yes, in a file you hold; implemented and verified, observed by the operator's software and recorded as such, not proven, on the GitHub path; tested and assessed, no, those stay in CI and review evidence you obtain separately; complete population, not shown by any receipt, reconcile against the platform's merge list.

## What it replaces

- The screenshot of a pull request and the review comment as evidence of approval: the receipt carries the approval bound to the content digest, signed by the approver's credential.
- The exported platform log as the only evidence that a change passed an approval: the receipt carries the consumed approval and the observed merge, chained to the previous receipt.
- The walkthrough with the operator to reconstruct who approved what: the bundle holds the mandate, the policy and the approval; you read them yourself.
- Trust in the vendor's or the operator's statement: the verifier runs on your machine with the operator's published keys.

## When you need it

- A change-management control test under DORA Article 9(4)(e), NIS2 6.4 or SOX ITGC where the change population is produced by coding agents.
- An ISAE 3402 Type 2 period where the control is automated and would otherwise leave no evidence to test (A29, A31).
- A sample that must show the approval was for this content and not another, after a rebase or a rewritten history.
- Due diligence on a target that runs coding agents on production repositories.

## What to request from the auditee

One sentence for your request list:

~ For the agent-authored changes in our sample, please provide the signed receipts and the published keys that verify them, and flag any sampled change for which you cannot supply a receipt.

Then reconcile the receipts you receive against the platform's own list of merges for the period; the receipts cannot do that reconciliation for you.

## First step

Take the public receipt of the demo deployment, run the verifier with the published pin, and read the output field by field; [the walkthrough on this site](check.html) takes under ten minutes. Then ask the operator you audit for their pin and the receipts branch of their repository. From there you can sample, or verify every receipt in a period, without asking the vendor anything. The specification and the conformance vectors are in the [repository](https://github.com/coderifts/riftseal).
"""},
{
"file": "platform.html", "title": "For platform and security teams", "desc": "What runs where, what the installer enforces and measures, the keys and their custody, and the known limits.",
"next": "Also: [For teams running coding agents](teams.html) and [For auditors and compliance teams](auditors.html).",
"text": """
# For platform and security teams

> A personal access token on a bot account is a standing credential for everything it can reach; here the agent gets a short-lived token per request, scoped to one repository.

## Your situation

You own the branch protection, the rulesets, the bot accounts and the tokens. Agents turned the bot account from an exception into the main author on some repositories, and a personal access token on that account is a standing credential: valid whether or not anyone approved the current change, and valid for everything the token can do, until you rotate it. The questions land on your desk: what could the agent's credential do, for how long, who can write to the protected branch, and did that list change since the last audit. You want the agent to have less, the approval to be bound to content, and a record you did not have to trust the platform for.

## What runs where

Everything runs on machines you control. There are three processes and one external surface:

- the issuer, which holds the mandate and policy, renders changes, takes approvals and signs one-time approvals; it listens on loopback for the agent and on a public webhook URL for the platform;
- the approver service, which serves the approval page over mutual TLS and talks to the approver's authenticator; it listens on its own name and port and never reaches the agent;
- the required check and receipt writer, started together with the issuer, which observes the merge queue and writes receipts;
- the published branch of receipts and the pin file, which are the only things an outside verifier needs.

The agent gets a short-lived installation token per request, narrowed to one repository and one workload named in the mandate, and revokes it on failure. The App private keys stay on the deployment machine with mode 0600 and are checked by the preflight; they are the standing secret of this design, held by you, not by the agent.

A real trace of this path: the public receipt 0c939fc9 records pull request #62 of coderifts/demo, merged on 11 December 2026: token issued, content rendered and approved, required check passed, merge observed, receipt published. The [check page](check.html) verifies it; the auditor and engineering pages read the same file.

## What it replaces

- Standing write tokens in the agent's hands: a per-request, repository-scoped installation token that the agent cannot widen.
- Bypass actors and direct merges by the agent's account: one required check, a merge queue of one, rulesets written and measured by the installer.
- Reading the rulesets by hand to confirm nothing changed: the preflight measures twelve lines against an owner-signed baseline and stops on a failing one.
- Keys on the machine that runs the service: the owner key is moved to external media and the preflight fails while it is still there.

## When you need it

- A token rotation or leak review where you have to say what the agent's credential could do and for how long.
- An audit request for the writers of a protected branch and the proof that the list did not change between tests.
- A fleet of agents on repositories where a human approval must be bound to content, not to an account.
- A policy that the approver's key must be hardware-backed and attested, enforced at enrollment, not in a document.

## What the installer enforces and measures

The installer writes the rulesets and then measures them, and the preflight reports twelve lines, each PASS or FAIL with the reason: the configured files and their permissions, each App's exact permissions and event subscriptions, the installations' repositories, the writer inventory against an owner-signed baseline, the merge queue of one with the required check bound to the check App, the protection of the two receipt branches, the approver certificate and its trust, the public webhook reaching the running process, the executor App being no bypass actor, the owner signing key being off the machine, the issuer endpoint certificate, and the mandate history under the pin. A failing line stops the run. The twelve lines of the demo deployment, run against the live process, are published in the repository.

## Keys and custody

Three roles, three keys. The owner key signs the mandate, the policy and the writer baseline; it is generated on the deployment machine, moved to external media, and the preflight fails while it is still on the machine. The issuer and executor keys stay on the machine. A recovery key, pinned by its public half, lets you replace a compromised owner key; the recovery seed is written down once and never stored on a machine. Key changes are signed objects in the bundle, so a verifier sees the chain, not a replacement.

The approver's credential is a WebAuthn credential registered through the approver service, with direct attestation checked against the FIDO MDS list you ship, user verification required, and synced credentials refused in the solo profile. The solo profile specifies a hardware security key for this; a software authenticator exists for the self-test and is what the demo deployment runs today, and its receipts say so.

## What you give up and what you keep

You keep your branch protection, your CI and your review rules; the gate is one more required check. You give up direct merges by the agent's account and standing write tokens in the agent's hands. The merge queue of one is a throughput cost, and it is deliberate: with two changes in a group, a receipt could not say which approval the merge consumed.

## Threat model, measured

> Five cases, read from the code at commit 37ff545 (release 0.1.0) and checked again at commit c775ef9 (release 0.1.2) of the riftseal repository. Each row says what the software stops, what the receipt or the bundle shows afterwards, and what the profile places outside its scope. GitHub's own enforcement of rulesets, merge queues and token permissions is GitHub's part and is not measured here.

| Threat | Stopped by RiftSeal | Visible afterwards | Outside the scope
| Stolen agent token (the PR App installation token, narrowed to one repository) | It can push, open a pull request and enqueue it. It cannot post the required riftseal check, which is bound to the check App, and the check passes only if the merge result tree hashes to the tree_sha256 the approvers' Permit binds; each Permit is consumed once. | The receipt names the enrolled workload, not the token. Token issuance is a runtime log line. | Pushes and pull requests that never reach the protected branch leave no receipt.
| Stolen approver credential | One credential is one of the m distinct approvals. It cannot request a Permit (that takes a workload certificate in the mandate's scope), cannot perform owner operations (owner role and a device-bound key) and cannot change the mandate (the pinned owner signing key). | The Permit carries each approval's credential_id. Revocation is a new owner-signed mandate without the credential; the mandate epoch steps and Permits of the old epoch are refused at activation. | With m = 1 the stolen credential is the approval.
| Compromised host running the issuer and the service | The merge is not stopped: the host holds the issuer and executor signing keys and the GitHub App keys, the check App's included. The service refuses to start if it finds the owner signing key on the host. The host cannot produce approver assertions. | The verifier checks approvals against the owner-signed mandate and rejects a mandate signed by an issuer key. The countersignature is the issuer's own, not independent. A Permit with decision auto carries no approvals to check. | The profile places a compromised or lying issuer and the owner's root keys outside its scope (MIP-DIV-20, -21, -22).
| GitHub admin or bypass actor | Provisioning writes rulesets with an empty bypass list, a merge queue of one, a required check bound to the check App, and force-push and deletion rules; the preflight fails on any writer outside the executor, bypass actors included; a consumption needs zero such writers. A direct merge past GitHub's ruleset is not stopped. | A commit on the protected branch without a receipt is found by reconciliation and blocks new Permits for that target. Receipts carry writers_outside_executor_at_consumption, the inventory state at issuance and at consumption, writer_baseline_digest and observed_via. | The receipt does not prove which tree GitHub merged: the merge is GitHub's and outcome is the executor's observation.
| The platform itself | No. Commits, trees, blob bytes, compares and the merge come from GitHub's API; webhook signatures only show that the sender holds the shared secret. | RiftSeal computes tree_sha256 itself from the bytes GitHub serves and compares it with the approved binding. The offline verifier does not link observed_tip_oid to the Permit's package_digest. | A platform that serves one tree to the check and merges another is outside the profile.

Three measured notes:

- The hosted GitHub path runs observe-only: it refuses a TPM store, its receipts carry enforcement observe and prove at most decision.
- Since release 0.1.1 the time on the hosted path is a reading of two NTS-authenticated network time sources (RFC 8915); when the reading is not available, nothing is consumed and no receipt is written. Receipts written by release 0.1.0 carry the deployment's own clock with a fixed bound of 120 milliseconds, although their clock_source field reads nts.
- Outbound connections on the hosted GitHub path, read from the code at commit c775ef9 (release 0.1.2): the GitHub REST API, a probe of the deployment's own public webhook URL, a TLS handshake with the deployment's own issuer endpoint during preflight, and the two network time sources named in the signed policy (NTS key exchange over TLS on port 4460, NTP over UDP on port 123). In release 0.1.2 the code on this path contained no network timestamp client; since release 0.2.0 the list adds the timestamp authority at the URL named by RIFTSEAL_RUNTIME_TSA_URL, over HTTP or HTTPS, when the policy names a tsa source and the variable is set. The tunnel is run by the operator, not by this code. Other paths of the same package (the approver and executor clients, the broker, the database and the TPM transports) open their own connections and are not part of the hosted GitHub path.

## Releases 0.2.0 and 0.2.1 on the hosted path

> Read from the code at commit 4b065de (release 0.2.1) of the riftseal repository.

- Since release 0.2.0 the hosted runtime appends a signed line to receipt-checkpoints.jsonl in its store directory after every receipt, checks that record against the receipt chain at every start, and does not start when the two differ. In release 0.2.0 `riftseal-github pin-head` prints the last line as the pin's receipt_chain_head element, and `riftseal-provision pin-extend --receipt-chain-head` writes it into the pin the operator publishes. Since release 0.2.1 a record that is missing over a chain with receipts, or one line behind it, is continued at the start with one checkpoint_missing or checkpoint_behind alert in alerts.jsonl.
- Since release 0.2.0 the hosted path can anchor each receipt with an RFC 3161 timestamp, as an option. The timestamp authority's address is the deployment's RIFTSEAL_RUNTIME_TSA_URL and its key is the tsa element of the policy's anchor_sources. The token goes into the receipt's unprotected header label 270 (3161-ctt) before the receipt is written, and the countersignature is then anchored. Without a token the receipt is written as before, and the issuer writes one anchor_unavailable alert per cause. In release 0.2.0 the token does not raise proves on the hosted observe path; the ceiling stays decision_observe. The reader of release 0.2.0 pins the authority's key by its subjectKeyIdentifier and does not read the token of an authority that identifies its signer by issuerAndSerialNumber.
- In release 0.2.1, on the merge_group event, the required check reads the merge result tree, computes its tree_sha256 and compares it with the binding in the Permit; a different tree fails the check.

## Known limits

On the GitHub path the software observes the merge; GitHub performs it. The receipt's ceiling is decision, and the receipt states it. A break-glass approval merges without a receipt. Log completeness is unproven until anchored logs ship. The hosted platform is not a trusted server in the profile's sense, so a receipt from this path never claims the transition itself; that claim is reserved for paths where you run the server, such as a git hook, which has no shipped command yet. Alerts raised by the issuer, including a commit found without a receipt, are written since release 0.1.1 to an append-only alerts.jsonl in the store directory; there is no reader command yet, the operator reads the file.

## First step

[Verify the demo receipt](check.html) with the published pin, then read the installer's section in the [repository](https://github.com/coderifts/riftseal) and run the preflight in a scratch repository. The preflight tells you what the platform side is missing before anything is written.
"""},
{
"file": "get-it.html", "title": "Get it", "desc": "The software is free and open; onboarding per organization; evidence assurance on request.",
"next": "The code: [github.com/coderifts/riftseal](https://github.com/coderifts/riftseal). The verifier: `npm install -g riftseal`.",
"text": """
# Get it

## Software: free and open

The issuer, the executor, the installer, both verifiers and the specification are published under an open license. You run them on your own machines; nothing is hosted by us and nothing in the verification path depends on us. The source, the conformance vectors and the regeneration scripts are in the repository, so every claim on this site can be checked against the code.

    npm install -g riftseal
    git clone https://github.com/coderifts/riftseal

The npm package is the verifier: it checks receipts. The gate itself is the rest of the repository and a deployment: a GitHub App with its private key on your machine, the rulesets and merge queue the installer writes and measures, the approver's credential, the owner key on external media, and the preflight that fails while any of that is missing. [How it works](how-it-works.html) walks through the parts; the install guide in the repository walks through the commands.

Release 0.2.0 adds two commands to a deployment: `riftseal-github pin-head`, which prints the head of the receipt chain for the pin, and `riftseal-provision anchor-sources set-tsa`, which names a timestamp authority in the policy; `riftseal-provision pin-extend --receipt-chain-head` writes the head into the pin. The section "Upgrading a deployment to 0.2.0" of docs/operations.md in the repository lists the steps from release 0.1.2.

## Onboarding and support: per organization

A solo deployment on a laptop is a measured path and needs no help. A team deployment usually does: the mandate and policy for your repositories, the approver setup, the merge queue and rulesets on the platform, the keys and their custody, and the first audit pack. We do that with you, per organization, at a fixed scope agreed in advance. Pricing on request; there is no per-approval and no per-receipt price, and there never will be, because a price per decision would be a reason to skip decisions.

## Evidence assurance: on request

For operators whose receipts will be read by auditors or regulators, anchored logs (so that completeness becomes provable) and timestamp chain verification are planned; release 0.2.1 has neither, and release 0.2.0 added the RFC 3161 timestamp on each hosted receipt, checked against a key the operator pins. These carry outside costs (timestamp authorities, witnesses) and are planned as a subscription per deployment. If this is what you need, tell us before it ships; it is built with the first such operator, not before.

## Rendering translator add-on

The git rendering is included. The CodeRifts translator, which renders API contract changes for approval, is an add-on sold through CodeRifts Team checkout and plugs into the same gate.

## Contact

Write to security@coderifts.com for anything security related, and to hello@coderifts.com for onboarding and evidence assurance. Both addresses are the ones published on [coderifts.com](https://coderifts.com/).
"""},
{
"file": "keys.html", "title": "Keys", "desc": "The public key material of the demo deployment: pin, SHA-256 and fingerprints.",
"next": "Use them on the [check page](check.html).",
"text": """
# Keys

> Everything on this page is public key material. It lets you check that a receipt was written by the deployment it claims, with nothing taken on trust from us.

## Demo deployment (riftseal-base-2), provisioned 2026-12-07

Pin file: https://raw.githubusercontent.com/coderifts/demo-permits/refs/heads/main/riftseal-base-2-pin.json

SHA-256 of the pin: `91484ce4325eb6aae5567935ca23f8d2830d723355c6dd8ca62910aeec57377b`

Owner key fingerprint: `6ae650f638f97ac5499f7c146f2eb85ed3f03501205290fca0e5302f7912be33`

Issuer key fingerprint: `6fc14c0165d99112d406873fe4dafc6381a739986f6a0a55af2e635a1c6eb87e`

Recovery key fingerprint: `941e1db56274d15f3ff7d67c5c552f2638652565878e209d14ebf903fe9a7832`

Receipts: branch coderifts/receipts of github.com/coderifts/demo-permits, one bundle.cbor per receipt under receipts/<jti>/. The branch and the main branch are protected against force pushes and deletion, with no bypass actor.

Earlier deployment: receipts written before 2026-12-07 were signed by a different key set and are not accepted under this pin. That is the pin doing its job, not a defect.

If the fingerprints on this page and the pin file you downloaded ever disagree, do not use either; write to security@coderifts.com.
"""},
{
"file": "security.html", "title": "Security", "desc": "How to report a vulnerability, and where the scope and the stated limits are.",
"next": "",
"text": """
# Security

Report a vulnerability to security@coderifts.com; the contact is also in https://coderifts.com/.well-known/security.txt. Put no secret in the report. We follow coordinated disclosure with a 90-day window, acknowledge within three working days, and publish the fix and an advisory no later than 90 days after the report; there is no bug bounty. The full scope, and the list of stated limits that are not defects, is in [SECURITY.md](https://github.com/coderifts/riftseal/blob/main/SECURITY.md) in the repository.
"""},
]

