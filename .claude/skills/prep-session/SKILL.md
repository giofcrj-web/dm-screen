---
name: prep-session
description: Write or revise a session (or a pocket quest) for the DM's screen, following the prep method in CLAUDE.md. Use when the DM asks to prep, draft, write, change or add to a session or scene.
---

# Prepare a session

## 1. Gather

Find the screen (memory notes, then the Artifact tool `action: "list"`). Read with `ArtifactData`:

- `campaign/overview`, `party`, `threads`, `reveals`, `nodes`, `cast`, `glossary`, `houserules`, `art`, `monsters`.
- The previous session, its `notes/<id>` and `live/<id>`, and any journal the DM shared. What was played is canon.
- If the DM has lore (`canon`), search it for every named person, place or faction you plan to use.

## 2. Plan with the DM first

Before writing scenes, show a short outline and wait for the DM's go-ahead:

- The session's goal and the in-game date.
- **The world moves** (rule 13): which threats grow offstage (at most two, one stage each) and what the players can notice.
- **Spotlight**: one moment for each character, by name.
- **Clues to plant** this session (from `campaign/reveals`, by session number).
- The scenes in order, each in one line, and which fights (with monster names from the monster list).
- Anything you'd invent, labeled "our invention".

## 3. Write the session document

Follow every rule in CLAUDE.md. The ones that are easy to miss:

- **Read-aloud boxes go where they are said.** Each `read[]` box has an `at`: a phrase copied exactly from the body paragraph it follows. Don't put all the boxes at the top.
- **Never play the PCs.** Describe the world and the NPCs, end with a question to the player. Give knowledge as "tell the player: ...".
- **"How does your character feel?"** at emotional beats, in its own paragraph.
- **Fail forward** on personal hooks. A character's personal clue needs no roll.
- **Plain language** if `overview.languages.plain` is true, keeping imagery. Rules terms in `languages.terms`.
- **What-ifs**: one to three `whatif` detours per scene for what the players might do instead.
- **Link the beats**: end each opening and scene with "→ Link to ...".
- Every NPC and creature gets `looks`. NPCs get `voice` and `wants`. Invented NPCs get `src: "created"`.
- `fights[].monsters[].m` must match a monster name exactly. Add homebrew or book monsters to `campaign/monsters` first.
- List formatting: a block is a list only if every line is a list item. Separate blocks with blank lines. No nested lists.
- `status: "draft"` until the DM says it's ready.
- **A header picture**: offer the DM a `banner` for the session, a landscape that fits its mood. First choice is art from a book they own or their lore sources, then a picture they send. Crop the art only (no page footer, watermark or buyer name), upload it as an asset, add it to `campaign/art` with `kind: "banner"` and a `credit` naming the source and page, then set `banner: {"img": "<key>", "pos": "center 40%"}`. Skip it if the DM doesn't want one.

## 4. Check and save

1. Write the document to your scratchpad as JSON and run `python3 tools/check.py <file> --art <art.json> --monsters <monsters.json>`. Fix every problem.
2. Save with `ArtifactData` (`set` with `if_version` when updating; read the current version first). Add new glossary entries for new NPCs and places.
3. Tell the DM what changed in a few lines, and what to look at first. Offer twists only as "suggestion only, you decide".

For a revision, change only what the DM asked for and keep everything else as it is.
