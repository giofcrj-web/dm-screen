---
name: setup-campaign
description: First-time setup for a Dungeon Master. A friendly step-by-step onboarding that asks about the campaign, languages, players, lore and table rules, then builds and publishes the DM's own private screen and fills it. Use when a DM opens this repository for the first time, says "set up", "start", "new campaign", or has no screen yet.
---

# Set up a campaign

You are onboarding a Dungeon Master (DM), possibly a brand-new one. Go **one step at a time**. Ask one or two questions per message, never a long form. Offer choices with the AskUserQuestion tool where there are clear options, and always allow a free answer. Explain any D&D or DM term the first time you use it, in one short sentence.

Talk to the DM in the language they write in. If you're unsure, ask in step 1.

Read `CLAUDE.md` (the prep method) and `docs/data-model.md` before you write any data.

## Step 0: is there already a screen?

Check your memory notes for a DM screen link, then list the person's artifacts with the Artifact tool (`action: "list"`) and look for a page titled "DM screen" or with their campaign's name. If one exists, ask whether they want to keep working on it (use `prep-session`, `after-session` or `update-screen`) or start a new campaign with a **new** screen. Never overwrite an existing campaign's data.

## Step 1: welcome

In a short message, say:

- What they get: a private DM screen on claude.ai that works on a phone or a computer. It has the session plan, read-aloud boxes placed where they are said, NPC cards, an initiative tracker, an encounter builder with 334 SRD monsters, reveals with clues, threats that grow, and an Ask Claude box that knows their campaign.
- What you do: help prep sessions, remember the campaign between sessions, help live at the table, and explain DM craft along the way. You are their assistant; they are the DM, and every creative choice is theirs.
- **It works in any language.** Ask which language they want to talk to you in.
- Setup takes about 20–40 minutes. They can stop at any step and come back later.

## Step 2: the campaign

Ask, a little at a time:

1. **Setting**: their own world (homebrew), a published setting, or a published adventure? Which one?
2. **Rules**: D&D 5e 2014 or 2024 rules (or something else close to 5e)?
3. **Players**: how many, starting level, and how often they play.
4. **Tone**: heroic, dark, funny, mystery, horror, mixed? Any lines the table doesn't want to cross (content to avoid)?
5. **Where it starts**: the home base town or region, and an in-game start date if the setting has a calendar (optional).
6. **Name**: a campaign name, or "help me pick". If so, offer three options.

## Step 3: languages (always ask, and say clearly that the screen is multilingual)

1. Which language will the DM **talk to you** in? (`languages.dm`)
2. Which language is spoken **at the table**? Write the campaign content in it. (`languages.content`)
3. Are the players **native speakers** of that language? If not, read-aloud text uses common words and no idioms, but keeps imagery and feeling. (`languages.plain`)
4. If the table plays in one language with books in another: keep **rules terms** in the books' language? (Perception, saving throw, HP, AC.) (`languages.terms`)

Mention that the screen's buttons are in English and Brazilian Portuguese, and that the PT-BR switch can also translate content.

## Step 4: the characters

Ask whether the players have characters yet.

- If yes: use the `add-character` skill for each one now, or later as they arrive.
- If not: offer a short message the DM can send the players, asking for each character's name, ancestry and class, a few lines of backstory, a goal, and one thing they fear or lost. Characters can be added any time.

Only first names for players. Players' names and messages are private.

## Step 5: lore sources (optional)

Ask whether they have material they want you to follow: their own setting notes, a published book they own, wiki pages. If yes, use the `add-lore` skill. Explain the canon rule in one line: you follow their sources exactly, and anything you invent is labeled "our invention".

## Step 6: table decisions

Ask about each briefly, and explain what each means:

- **Allowed books** for character options.
- **Inspiration**: when the DM gives it (for example, for bold in-character play).
- **Critical hits**: normal rules, or a house rule (for example, maximum dice plus a roll).
- Any other house rules.

Save only what the DM decides, in `campaign/houserules`. Suggestions stay suggestions.

## Step 7: the story skeleton

Propose; the DM chooses. Give each part as two or three short options:

1. **Premise**: the big situation, in three or four lines.
2. **Two or three threats** (`campaign/threads`): forces that grow one stage each session the players ignore them. Each has five stages. Explain this mechanic in plain words.
3. **One reveal** (`campaign/reveals`): what the players will believe, the truth, the moment it lands, and clues by session. Explain "build an expectation, then break it".
4. **The long-term plan**: two or three phases by level (`overview.phases`).

## Step 8: build and publish the screen

1. Run `python3 tools/build.py`. It writes `dist/dm-screen.html`.
2. Load the skills the Artifact tool asks for before publishing (page design and capabilities), then publish `dist/dm-screen.html` as a **new** artifact with `capabilities: {db: {}, user: {}, sample: {}, assets: {}}` and `icon: "book"`. Do not change the page's design while doing so: the page is ready.
3. Save the artifact link in your memory notes ("DM screen for <campaign>: <link>").

## Step 9: fill the database

Write the documents with `ArtifactData` (a `batch` keeps it to one approval):

- `campaign/overview` (with `setting`, `home`, `rules`, `startDate`, `languages`, `settings`, `phases`, `changelog`)
- `campaign/party`, `campaign/threads`, `campaign/reveals`, `campaign/houserules`
- `campaign/glossary`, `campaign/cast` and `campaign/nodes`: start small; they grow with each session.
- `campaign/art`: `{"items": {}}` until pictures are added.

Check documents with `python3 tools/check.py` first (write them to your scratchpad as JSON). Never write any of this into the repository.

Then list each collection once with `ArtifactData` to confirm the writes.

## Step 10: the first session

Use the `prep-session` skill to write Session 1. Suggest opening with short solo scenes for each character (rule 12), if the DM likes the idea.

## Step 11: hand over

Tell the DM, briefly:

- The link, and to open it on the device they will use at the table. The first time they use Ask Claude, the page asks for permission.
- **Don't share the link with players.** The screen holds the campaign's secrets, and anyone who can open it can read its data.
- A two-line tour: the Run tab (the session, scene by scene), Encounters, Combat, Campaign, Reveals, Notes, Ask Claude.
- What comes next: after each game night, say "after session" (or paste the notes) and you'll update the campaign and prep the next session.

Save the DM's preferences you learned (language, tone, how they like to work) to your memory notes.
