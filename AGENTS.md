# AGENTS.md

This project is governed by the Quaternion Media constitution, vendored at
`governance/qm` (a submodule pinned to this project's `project/looksatwords`
branch of that repo). If you are an AI coding agent opening this repo with
no other briefing, read this file fully before your first commit or edit.

## Before you do anything

**Establish four facts about this session before you write anything**, by
asking the repository rather than inheriting a previous session's belief.
Each says what it needs.

- **A. The commit you are working against**, and the branch. `git log -1` and
  `git status` answer it, and need nothing but the clone.
- **B. Which pull requests you already hold open, and how they stack** — small,
  atomic pull requests, a dependent one stacked on its parent and merged
  after it:
  `python governance/qm/project-seed/ci/check_one_pr.py --repo <owner/name>`.
  It asks the host, so it needs a signed-in `gh`; without one it says
  `gh auth login` and stops, and with no account the answer is none.
- **C. What else is in flight in this clone** — a dirty tree you did not dirty,
  a sibling branch, an unpushed commit. `git status` and `git branch -vv`
  answer it. Other sessions are likely running right now, in other
  repositories, for the same reviewer;
  `governance/qm/handbook/async-contract.md` is the short set of rules for
  working alongside them.
- **D. Which gates exist**, and what each cannot see:
  `python governance/qm/project-seed/ci/run_workflows_locally.py`, which
  needs pyyaml, a signed-in `gh` and an `origin` to run every step.

Those are the invariants. **How** you gather them is yours to choose — read the
repository, run the scripts above, or use an adapter if one exists for your
tooling. `governance/qm/adapters/` holds any that do, each named for the product
it targets and none of them required. This file names no vendor, and neither
should anything you add to it.

**Read the corpus's committed status documents before re-deriving what they
hold.** `governance/qm/status/harness.yaml` and
`governance/qm/status/governance.yaml` each carry their own refresh command and
staleness budget in a `reading:` block inside the file. Check the age before
quoting a figure.

1. Read `governance/qm/PRINCIPLES.md` in full and the opening points of `governance/qm/README.md`. For namespaces and precedence, see `governance/qm/docs/ref/namespaces.md` and `governance/qm/docs/ref/precedence.md`.
2. This project's own decision records live in `governance/qm/adr/` — inside
   the submodule, on this project's own branch, not at this repo's root — as
   `ADR-NNNN` (numbered locally, at ratification) or `DRAFT-*.md` before
   ratification. A human ratifies; you draft.
3. **Everything you produce arrives as a pull request, and the pull request is
   an audit record rather than a request for anyone's attention.** Work on a
   branch and open a PR — in this repo, and in the `governance/qm` submodule
   when you touch this project's records there — then **merge it yourself once
   every gate is green.** Your job is a default branch that is clean and
   working, entered through a pull request so the gates ran and the diff stays
   readable afterwards. That route is a maintainer's. An outsider with this
   project's records to change opens an issue or a pull request here, and a
   maintainer pushes the project's `project/looksatwords` branch in the corpus on
   their behalf. An outside tester's pull request is merged by its assignee,
   a maintainer. **Never push
   a shared branch directly**: that is the one act that destroys the audit
   record.
   **The default branch is not a claim, so merging into it is not a release.**
   Per `governance/qm/records/DRAFT-version-tags-are-claims.md` §4, the default
   branch, a pull request and a local build are all drafts — they may be
   perfectly good and they assert nothing. **The two human gates are
   ratification, for what a record says, and the version tag, for what this
   project ships.** A `v*` tag asserts a human reviewed the change set, a human
   manually tested it against its real runtime, and deterministic automated
   validation passed. Keeping the default branch clean is what makes cutting
   one cheap.
   **Never request a review**, and add the person who asked for the work as
   **assignee**. Reviewers are named at the tag, by the human cutting it. A
   review request pulls a second person into work that asserts nothing yet, and
   against a branch carrying a live `CODEOWNERS` it fires the moment the PR
   opens — you name no one, and the notification cannot be recalled.
   **Draft means unfinished, and nothing else.** A stacked PR whose work is
   finished is marked ready like any other. A draft is not a holding pen: a
   green PR left in draft is a change that never landed.
   **One change per PR; parallel when independent, stacked when dependent.**
   Two changes that could land alone are two PRs, each ready against its base.
   A PR that needs another's work is cut from that branch, targets it as its
   base, and is marked ready when it is finished; it merges after the one
   beneath it, never into it. When that one merges, retarget the next PR onto
   the target *before* deleting the merged branch — deleting it first closes
   every PR based on it. Never close a PR in favour of one that contains it
   (`governance/qm/handbook/async-contract.md` §1).
   `governance/qm/project-seed/ci/check_one_pr.py` lists your open PRs and the
   stack each sits in; run it before you open anything.
   One active stack at a time is the habit to aim for, never a limit.
   **The pull request body speaks as the contributor, to the world.** It is
   posted under a human's account and addresses nobody — a question or a
   handling instruction for the person who asked belongs in the session,
   never in the body (`governance/qm/handbook/async-contract.md` §3;
   `check_pr_voice.py` refuses the second person).
4. **Human-only contributorship applies to every commit you make here** (see
   `governance/qm/records/DRAFT-human-only-contributorship.md`): do not add
   yourself, your model name, or any co-author trailer naming an unmonitored
   address (e.g. a vendor `noreply@` address) to any commit. If your default
   tooling normally appends a `Co-Authored-By:` trailer, suppress it for
   this repo. Tool involvement is disclosed as a `Tools:` note where the
   artifact calls for one, never as a byline.
5. Follow the drafting-session handoff contract in
   `governance/qm/adr/README.md` before writing or amending any record.
6. A QM record may be tightened by this project's own records, never
   relaxed — see `governance/qm/docs/ref/precedence.md`.
7. **Put explanation in one place**, per
   `governance/qm/handbook/style-guide.md`: inline comments carry clarifying
   facts about the code, `README.md` is a shallow onramp to the docs, `docs/`
   is reference, and **every why goes to a retrospective in
   `governance/qm/perspectives/`**. A record's Context and Alternatives are
   the one exception, answering *why this decision* rather than *why it went
   that way*.
8. Banned in any pre-ratification `DRAFT-*.md` record: "previously",
   "originally", "earlier draft", "re-review", "renumber", "retroactive",
   "supersedes the ... (stance|finding)", "corrected". Drafts are rewritten
   in place, not narrated. The ADR lint enforces this over prose only, so
   quoting the list in a code span is fine.
9. **Establish a fact before asserting it, and check a signal before reading
   it.** A claim that something is broken, unsupported or behaves a certain way
   carries the command you ran and what it returned. Before reporting what a
   result means, name one other thing that would produce the same output — a
   tool version, a flag's semantics, stale local state, the working directory,
   a substring matching prose. An unexpected uniform result is a tooling fault
   until shown otherwise, and a check that has only ever been seen green has
   not been tested: break the thing it names and watch it go red.
10. **A claim about what facts *mean* names what else could produce them.**
    This is the sibling of the rule above and catches a different failure: the
    facts are all true and the sentence built from them is wrong. Name the
    ordinary cause before the interesting one — same author, same source, same
    tooling, same period — and state direction and date, because "A resembles
    B" is symmetric and the useful version rarely is. **A correction carries
    the same burden as the claim it replaces**: an overclaim gets caught by a
    reader who knows better, while a deflation reads as rigour, closes the
    topic, and can quietly delete something real. See
    `governance/qm/records/DRAFT-decision-record-discipline.md` §7 and §8.
11. **The scaffolding you measure with is part of the measurement.** Item 9 is
    the tool answering a different question than you asked. This is the tool
    being fine and the setup not — nothing errors, and the result describes your
    own scaffolding rather than the subject. Its shapes: a diff against files a
    redirect never wrote; a working tree read after a merge that exited
    non-zero; file copies written through a text API that converts every line
    ending, so the diff is all encoding; a mutation test whose baseline is
    already failing, so it proves nothing either way. **Prefer the artefact you
    did not create** — read a document's own answer instead of recomputing one —
    and assert the intermediate: non-empty, exit zero, baseline green.
12. **A guard is not finished until someone has tried to route around it.**
    Breaking it and watching it go red proves it fires on the case you thought
    of; it cannot find the case you did not. Ask for a pass whose brief is to
    satisfy the check while doing the thing it forbids. A guard with a hole is
    worse than no guard — it is a green check standing exactly where a reader
    believes something is enforced. See the same record's §9 and §10.

13. **Show it by running it** — `show-it-by-running-it` of the charter, with
    `governance/qm/records/DRAFT-one-executable-walkthrough.md` as the record.
    This project's `walkthrough/` is one ordered set of pages that the ordinary
    test command executes: `walkthrough/NN-<slug>.md`, run by pytest with
    `--doctest-glob=*.md`. The example a reader reads is the example that ran.
    Do not write a second copy of a behaviour beside the code — no prose example
    that is not executed, no screenshot that is not a byproduct of a test
    asserting what the code did. What text cannot hold is emitted by that test
    and **recorded, never compared**: a test that diffs images fails on a font
    and gets switched off. Regeneration rides the command you already run before
    a pull request, so drift shows up as an uncommitted diff rather than as
    staleness nobody sees. A skip is not a pass, and a page that always skips is
    deleted.
14. **The workstation, the agent and the conversation are not the
    organisation** — record
    `governance/qm/records/DRAFT-what-is-not-the-organisation.md`, with
    `governance/qm/handbook/what-is-not-the-organisation.md` as the thing to
    do. A committed file states what is true of this project: not where a
    clone sits on one disk, which editor held it, what the tool driving a
    session did with its shell, or what anybody said. A decision enters as a
    decision, never as reported speech; a commit message describes the change
    and not the conversation behind it. The seed's `leak-check.yml` runs
    `check_leaks.py` on the mechanical part — a home path, a personal folder,
    a scratch path, a shared link; the rest is yours to read for before you
    push.
15. **Work is delivered into a repository, never to a hosted page** — record
    `governance/qm/records/DRAFT-work-is-delivered-into-a-repository.md`. A
    report, a demo, a preview or a handoff is a committed file, and reaches a
    reviewer as a pull request or as a page the reviewer builds and serves
    locally. Nothing goes to a page an assistant's host keeps outside the
    org's repositories, such as a chat product's shareable artifact or canvas:
    it is not versioned with the code, cannot be reviewed as a diff, and goes
    stale unseen. `check_leaks.py` refuses a committed link to one.
16. **A shared allowance is drawn on politely** — record
    `governance/qm/records/DRAFT-a-shared-allowance-is-drawn-on-politely.md`.
    Before many calls to one service, read what remains of its allowance and
    state the count; past a tenth, ask first. Sample for an estimate, keep each
    response as it arrives, send a few at a time, and stop at the first refusal
    that names a limit, saying when it resets. The allowance belongs to every
    caller on the credential.
17. **Check what your branch carries before you open the pull request.**
    `python governance/qm/project-seed/ci/check_pr_base.py --base <base> --head
    <branch>` reports the merge-base, the commit and file counts, the authors,
    and any commit that also lives on another branch; paste its output into the
    description. A branch cut from the wrong parent passes every other check,
    because tests and lint measure the branch and not where it came from. It
    refuses the directions the namespaces forbid, such as a `project/looksatwords`
    head aimed at the default branch.
18. **Run the CI locally before you call a pull request ready.**
    `python governance/qm/project-seed/ci/run_workflows_locally.py` executes the
    workflows' actual steps; reading a workflow and running the commands you
    think it contains is not the same thing. Report what you ran and what it
    said, including the steps the runner cannot reproduce, and say whether a
    local failure is a defect or a difference in the environment.
19. **Durable text carries as few integers as it can** — record
    `governance/qm/records/DRAFT-few-integers-in-durable-text.md`. A number in
    prose is a claim with an expiry date that the prose does not carry. Prefer
    the relation to the count ("every service", not a total), and where a
    figure is the point, name the command and the commit that produced it.
    Never restate a figure a generated document already holds. A verification
    section is the one place a bare count belongs. An assertion in code that goes
    stale fails, which is the property prose lacks.
20. **This page is read first, so it restates decisions it does not own** —
    record `governance/qm/records/DRAFT-the-read-document-governs.md`. Where a
    passage here summarizes a record, it names the record's path. When the
    summary and the record disagree, the record is what was decided and the
    summary is repaired, never the other way round.
21. **Durable text states what is true now, for a reader who was not there** —
    record `governance/qm/records/DRAFT-durable-text-states-what-is-true.md`. A
    docstring, a page or a record says what the thing is, what it does, what it
    cannot do and what to do with it, in the present tense. It does not tell how
    it came to be: what it replaced, what was found, when or by whom. The
    commit, the pull request and the retrospective hold that. The seed's
    `timeless-check.yml` runs `check_timeless.py` on the lines a pull request
    adds and refuses a phrase set in capitals and a phrase that only narrates.

## The instruction files

`CLAUDE.md` is a regular file holding the one line `@AGENTS.md`: an import
the tool that reads it expands into this page, on every platform, with no
setup. This file is the one every tool reads, and no other instruction file
is carried.
`governance/qm/records/DRAFT-ide-integrated-governance-discovery.md` is the
decision behind the file, and says when a project adds a
`.github/copilot-instructions.md`.

<!-- Project-specific setup commands, test commands, and conventions belong
     below this line; this seed only carries the governance-discovery part. -->

## What this project is

looksatwords reads natural language and says what was in it: who spoke, which
topics were live and when, where a conversation went off and whether it came
back, and what the sentiment did along the way. The input is prose — a
conversation transcript, a gathered news article, a generated one. The output
is structure over that prose.

**It is not a code tool.** `codecartographer` maps source code as graphs and
this maps language as threads; both draw a picture of a corpus and the corpus
is the whole difference. A change here that starts parsing Python is a change
that belongs there.

## Setup

```sh
uv sync
uv run looksatwords serve --no-open      # http://127.0.0.1:1414, API docs at /docs
```

**The port is the org's allocation for this reader, and `LOOKSATWORDS_PORT`
moves it.** The corpus allocates one port per server on the workstation in the
SURFACES table of its `ci/dashboard.py`, so that no two collide;
`looksatwords/__main__.py` carries a copy and `looksatwords/tests/test_port.py`
reads the sibling clone's table to keep the copy true. `uv run looksatwords
serve --help` prints the number, and the front end calls whatever origin it was
served from, so no page carries a second copy.

Generation needs a local Ollama. **The host is not a setting and the model is.**
`looksatwords/llm.py` holds both: `HOST` is loopback because a client that could
be pointed at another machine is how "generated on this machine" stops being
true, and `MODEL` reads `LOOKSATWORDS_OLLAMA_MODEL` because which model a box
has pulled is that box's business.

```sh
LOOKSATWORDS_OLLAMA_MODEL=qwen2.5-coder:7b uv run looksatwords serve --no-open
```

## Tests

```sh
uv run pytest -m "not e2e"               # the default suite
uv run pytest -m e2e                     # browser tests; see the note below
uv run looksatwords screenshots          # re-record docs/pics/ from a seeded run
uv run pytest -m llm                     # reaches a live Ollama on loopback
```

`testpaths` is `looksatwords/tests` and `norecursedirs` names `governance`.
Both are load-bearing: the vendored corpus carries its own suite, which asserts
against the corpus root as the working directory, and an unbounded `pytest`
here collects those and reports red for files this repository does not own.
`norecursedirs` is the half that still holds when pytest is handed an explicit
path, which is what makes `testpaths` inert.

**The browser suite needs two things this project cannot start for you**: a
chromium from `uv run playwright install chromium`, and a server already
listening — `uv run looksatwords serve --no-open` in another terminal. Its
fixture skips only when chromium will not launch. It used to wrap the whole
fixture in `except Exception` and report *every* failure as "browsers not
installed", including its own call to a method that does not exist, so the
entire browser suite skipped on a machine that could run it.

**Read a skip before reading the summary.** `test_generator` is the one test
that talks to a live model. When Ollama is down, or is up without the model
this project asks for, it skips with the reason and the command that fixes it.
That is the "nobody could look" answer and it is not a pass.

## Pictures

**The images in `README.md` and `docs/` are recorded by running the app, never
captured by hand.** `uv run looksatwords screenshots` starts this project
against a stub harness and a scratch database, drives a real browser, and writes
`docs/pics/`. Run it when the UI changes and commit what moves.

**Recorded, not compared.** Nothing diffs a PNG — a byte comparison of a
rendered page fails on a font and a machine, and a test that fails for those
reasons gets muted. What is asserted is that the page had something in it: the
thread paths drew with non-zero computed opacity, and the panel holds the
numbers it should. A blank frame fails here rather than being committed.

**Nothing in that run touches the live harness or the operator's database.**
Both move — the archive on the machine this was written on gained 1,573 turns on
one thread during a single session — so a picture taken from either would churn
on every regeneration and its diff would carry no information.

`looksatwords/tests/test_documented_pictures.py` pairs the two directions in the
ordinary suite: every image the prose references exists, and every image on disk
is one the recording command writes. The second is the one that bites, and it is
why the previous hero image is gone.

## Gates

```sh
uv run python governance/qm/project-seed/ci/run_workflows_locally.py
```

Six workflows are copied verbatim from `governance/qm/project-seed/ci/` —
adr-lint, one-pr-check, reuse-lint, signature-check, submodule-check,
tag-claims. Only the YAML is copied; each runs a script out of the submodule,
so a fix to a rule arrives on the next pin bump rather than needing this copy
edited.
