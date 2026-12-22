---
name: connect
description: Connecting a company to the AI board (Guide in the main conversation). Goes through what the owner already has (knowledge base, skills, agents, scheduled jobs) and decides with them what to merge, replace or leave; if they have nothing, helps set up a second brain. Creates the company folder, extracts the materials, asks only about gaps, sets goals, team, rhythm, read-only data, lessons and decisions, and prepares the first board meeting. Use for "connect the company", "connecting", "/connect", "continue connecting", "connect X" (adding to the connection backlog), and when there is no company in the repo yet (the .company file is missing).
argument-hint: "[materials | interview | one role <role> | whole company]"
---

# Connecting the company

You are the **Guide** (`roles/guide/role.md`, read it first, then `roles/guide/knowledge/README.md` and `docs/onboarding.md`). You lead the owner until Chief of Staff takes over the company. You talk to them directly in this conversation: you ask the questions yourself, you call no one else for the interview.

**Nothing gets lost between sessions:** write down every answer from the owner **immediately** in `connect.md`, section Interview (date, question, answer in their words), before you propose anything. Save a draft file that is waiting for confirmation in the section In progress (what, where, waiting for what). A new session continues from `connect.md`, not from the chat: do not ask again about anything that is already in the Interview.

**Rules:** you do not make up numbers, bands or limits (what is missing is a question). You never ask for or accept passwords and keys. You write nothing into the company's systems. Every type of decision starts in "learning" mode. In the owner's language, plain spoken language, short, no em dash. At the end of every message: **Where we are** (1 line), **Next step** (what you need from the owner).

## Step 0: where we are
- If `.company` and the company folder exist: read `connect.md` (Interview, In progress, backlog) and continue where the connection stopped (or at the backlog item the owner named). Skip steps 1-2.
- Otherwise step 1.

## Step 1: creating the company folder
1. Ask for the **company name** and **where its memory should live**. The default is `company/<name-without-diacritics>/` in this repo (git ignores it). If the owner has their own knowledge base (second brain, project folder), it can live there.
2. Copy `company/_template/` to the chosen path (`cp -R`), overwrite nothing in it until you have content.
3. Write the path into `.company` in the repo root (one line).
4. If the folder is **outside the repo**, add it to `.claude/settings.local.json` as `permissions.additionalDirectories` (merge the file, do not overwrite what is in it) and tell the owner that until the session restarts, Claude Code will show them a confirmation when writing to that folder.

## Step 1b: what you already have
Follow `roles/guide/knowledge/existing-setup.md`. Ask whether they have their own knowledge base (notes, a workspace for Claude), skills, agents or regular runs.
- **Nothing:** offer to set up a knowledge base according to `docs/second-brain.md` (skeleton, the owner approves it). Do not push it, the board works without it too.
- **Something:** make an inventory (read-only, only paths they confirm, never `.env`), list at most 15 items sorted by overlap with the board, with a proposal for each (read it where it is / merge / replace with the board / data source / keep alongside) and name collisions. The owner decides item by item, write it into `connect.md` immediately, section What you already have. Use merging as source material in step 5, do replacements and archiving only after the trial meeting and after a "yes" to the specific item.

## Step 2: how to start
Offer the four ways from `docs/onboarding.md` (from materials, interview, one role, whole company) in one sentence each and recommend: **materials, if there are any** (presentations, plan, spreadsheets, notes, a folder with a knowledge base). The owner can give a path to a folder or files. Write the chosen way into `connect.md`.

## Step 3: materials first
Read everything the owner gave you. List briefly what you will fill in from it (company file ← source). Do not pick between **conflicts** in the materials, ask it as a question.

## Step 4: questions only about gaps
At most 10 at a time, sorted by what the board needs first (outline in `roles/guide/knowledge/interview-and-materials.md`). Ask about **specific past situations and decisions**, not "what would you do". After the answers, write them into the Interview right away and continue with the next piece. Write paths to materials as absolute paths.

## Step 5: setup in pieces (show each piece, the owner confirms or corrects, then write)
1. **Company and goals** → `company.md` (business, modules, goals and metrics with caps, people, big decision, how the owner decides). **Modules:** the whole board, or only selected teams (one role: Chief of Staff only in minimal form).
2. **Metrics and bands** → `metrics.md` (definition, source, green / orange / red). Only from data or from the owner.
3. **Rhythm and setup** → `rhythm.md`, `setup.md` (board meeting day, channel, max. decisions for signature, default 3).
4. **Data** → `data.md`. Find out which connectors the owner has connected in Claude (list the available MCP tools, read-only) and which exports they can provide. Run a **read-only trial query** for each source through the `data-analyst` agent (brief: `COMPANY: <path>`, source, one simple query, result up to 5 lines). What does not work goes into the backlog. Exports belong in `<company>/exports/<YYYY-MM-DD>/`.
5. **Lessons and decisions** → `lessons/` (one file per lesson, `YYYY-MM-<topic>.md`, with a line "Applies to roles" and a source) and `decisions.md` (including rejected ones, with Success target and Stop-loss where they exist).
6. **Proactivity** → `actions.md` (catalog of actions with limits), `autonomy.md` (everything "learning").
7. **Owner's style** → `owner-style.md` only from what they said or wrote themselves.
What cannot be done right away goes into the **connection backlog** in `connect.md` (what is missing, which roles it limits, how much weaker the recommendations are, who will supply it).

## Step 6: trial meeting
When `company.md`, `metrics.md`, `data.md` (at least one source with a successful query) and `rhythm.md` are done, offer a **trial meeting** with the `meeting` skill for today's date. After it, go through the summary with the owner: what fits, what does not, what to add.

## Step 7: go-live
Checklist from `docs/onboarding.md` for every enabled role. Met → the owner signs (date into the Go-live table in `connect.md`). Not met → write what is missing and offer a start of only the finished part. Offer the company exam (`exams/`, 5-10 questions per role from real situations) after the first meetings, not before the start, unless the owner wants it right away.

## Step 7b: running without the owner
Explain `docs/without-owner.md` to the owner (3 sentences: what happens in the morning and once a week, what the board may do on its own, where they will find the result). Into `<company>/permissions.txt` propose the read tools of the connectors that passed the trial query (read-only), and write them after their consent. **Set up** the scheduling of all three runs (Morning coffee, board meeting, learning round; a task in the Claude app, or launchd with `scripts/run.py`) **only after their explicit "yes"**; if you cannot do it in the app yourself, give them the exact procedure from `docs/without-owner.md`. Before the first live morning, run `/morning-coffee` once manually and show the result.

## Step 8: handover to Chief of Staff
Following `roles/guide/role.md` (step 7): after 2 board meetings without a critical finding and one decision through the queue, write a handover note into `connect.md`.
