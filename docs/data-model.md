# Data model

The screen reads everything from its artifact **database** (the `db` capability). Claude writes these documents with the `ArtifactData` tool; the page writes a few of them itself (marked *page writes*). This file lists every document and field the page reads. A field the page does not read is ignored, so don't invent fields: add them here first, then to the page.

General rules:

- **Text fields are Markdown-light.** Fields shown as "md" support `**bold**`, `*italic*`, paragraphs (blank line), and lists. A block is shown as a list only if **every** line in it starts with `- ` (or every line with `1. `). There are no nested lists: separate blocks with a blank line.
- **Pictures** are never URLs inside session text. Upload a picture as an asset, add it to `campaign/art` under a short key (lowercase letters, digits and `-`, max 40 characters), and use that key in `img`, `imgs`, `portrait` and `banner.img`.
- **Ids** are short strings: lowercase letters, digits and `-`.
- Write a whole document with `set` (and `if_version` when updating), or merge fields with `update`. Read it back first when changing an existing one.

## Collections at a glance

| Path | What it is | Who writes it |
| --- | --- | --- |
| `sessions/<id>` | One session (or pocket quest) | Claude |
| `campaign/overview` | Name, premise, setting, languages, long-term plan | Claude |
| `campaign/party` | The player characters | Claude and the page (Party form) |
| `campaign/cast` | Recurring NPCs | Claude |
| `campaign/glossary` | Words the page underlines with a hover card | Claude |
| `campaign/threads` | Threats that grow when ignored | Claude |
| `campaign/reveals` | Planned twists, with clues per session | Claude |
| `campaign/nodes` | Ready-made situations and adventure hooks | Claude |
| `campaign/houserules` | The table's house rules | Claude |
| `campaign/music` | Mood playlists (Spotify links) | Claude |
| `campaign/art` | Every picture the page can show | Claude |
| `campaign/monsters` | The DM's own creatures, added to the monster list | Claude |
| `canon/<id>` | The DM's own lore sources, searched by Ask Claude | Claude (`add-lore`) |
| `notes/<sessionId>` | The DM's notes during play | page writes |
| `live/<sessionId>` | Scenes added during play | page writes |
| `screen/house`, `screen/reveals`, `screen/combat`, `screen/party` | Screen state | page writes |
| `i18n/<collection>-<id>-pt` | Cached Portuguese translations | page writes |

## `sessions/<id>`

```json
{
  "n": 1,
  "title": "The Drowned Bell",
  "status": "ready",
  "kind": "session",
  "level": 1,
  "date": "3 Rainmonth 1203",
  "updated": "2026-01-10",
  "summary": "md: what this session is about, in two to four lines",
  "banner": {"img": "art-key", "pos": "center 40%", "credit": "optional, else the art item's credit"},
  "world": {...},
  "sections": [...],
  "npcs": [...],
  "stats": [...],
  "fights": [...]
}
```

- `n`: the session number; sessions are sorted by it. `kind: "pocket"` marks a **pocket quest** (a side adventure for any night), listed apart and not numbered.
- `status`: `ready`, `draft` or `played`. The page opens on the first session that is not `played`.
- `date`: the in-game date at the start of the session (free text). With `campaign/overview.calendar`, dates written as `<day> <month> <year>` can be ordered.
- `world`: what moved offstage before this session (rule 13 of the prep method):
  `{"note": "md", "provisional": false, "moves": [{"thread": "A", "from": 1, "to": 2, "offstage": "md: what happened", "notice": "md: what the players can see"}]}`. `from` equal to `to` shows "holds at". `thread` is a `campaign/threads` id.

### `sections[]`: the scenes, in play order

```json
{
  "id": "s1", "n": "1", "title": "Rain on the Market",
  "where": "Market square", "time": "about 20 min",
  "before": "md: shown above everything (a reminder before the scene)",
  "body": "md: the DM's steps, paragraphs separated by blank lines",
  "read": [{"label": "Read aloud", "text": "plain text", "at": "a phrase copied from the body paragraph it follows"}],
  "tips": ["md: short DM tip"],
  "imgs": ["art-key"],
  "music": ["calm", "tense"],
  "whatif": [{"label": "They skip the market", "title": "...", "where": "...", "time": "...", "body": "md", "read": [...], "npcs": [...], "tips": [...]}]
}
```

- `id` must be unique in the session and stable: the DM's notes for the scene are saved under it.
- `n` is optional; sections without it (a "Before the session" checklist, for example) get no Done box and no detour buttons.
- **`read[].at`** places the box right after the body paragraph that contains that exact phrase. Without a match the box goes above the body. Always set `at`.
- `music`: ids from `campaign/music`; the first is the main mood.
- `whatif`: prepared detours. Each is a button under the scene; tapping it inserts the detour as a live scene. Its `npcs` use the same shape as session `npcs`.

### `npcs[]`, `stats[]`, `fights[]`

```json
"npcs":  [{"name": "Odo Brine", "role": "harbor master", "looks": "...", "voice": "...", "wants": "...", "img": "art-key", "src": "created", "srcNote": "our invention", "links": [{"to": "Mira", "pc": true, "how": "owes her family money"}]}],
"stats": [{"name": "Bell Wight (wight)", "meta": "Medium undead, CR 3", "looks": "...", "body": "md: the stat block", "img": "art-key"}],
"fights":[{"name": "Ambush at the docks", "monsters": [{"m": "Bandit", "c": 3, "label": "Dock thug", "hp": 9, "side": "foe"}]}]
```

- `src` is `book`, `wiki` or `created` and shows as a small tag. Every invented NPC gets `created`.
- Every NPC and creature gets `looks`. NPCs get `voice` and `wants`.
- A stat block's name in brackets at the end (`(wight)`) becomes a hover word in the text.
- `fights[].monsters[].m` **must equal a monster name** in the monster list (the SRD list plus `campaign/monsters`), exactly. `c` is how many, `label`, `hp` and `side` (`foe` or `ally`) are optional overrides. A fight with an unknown name adds nothing for that monster.

## `campaign/overview`

```json
{
  "name": "The Drowned Bell",
  "premise": "md",
  "setting": "Homebrew: the Saltmarch",
  "home": "Port Veyl",
  "rules": "D&D 5e (2014 rules)",
  "startDate": "1 Rainmonth 1203",
  "calendar": {"months": [["Rainmonth", 30], ["Sowing", 30]]},
  "sources": ["My setting notes", "Player's Handbook"],
  "loreNote": "optional: how to treat the sources",
  "languages": {"dm": "English", "content": "English", "plain": true, "terms": "English"},
  "settings": [["Players", "5, level 1"], ["Tone", "heroic"]],
  "phases": [{"name": "Act 1: The Bell", "levels": "1–4", "sessions": "1–6", "summary": "md", "current": true}],
  "twist": "md: optional, shown in a tip box",
  "changelog": [{"date": "2026-01-10", "text": "md"}]
}
```

- `setting`, `home` and `rules` tell Ask Claude and the scene writer where the game is. `rules` defaults to `D&D 5e (2014 rules)`.
- `startDate` is used when no session has a `date` yet. `calendar` is optional.
- `sources`: the DM's lore sources in order of trust (first wins on conflict). Strings or `{"name": "..."}`.
- **`languages`**:
  - `dm`: the language Ask Claude answers in.
  - `content`: the language of the campaign text, and of the scenes Claude writes live.
  - `plain`: `true` when the players are not native speakers of `content`. Read-aloud text then uses common words and no idioms, but keeps imagery.
  - `terms`: the language for rules terms (Perception, saving throw, HP) when it differs from `content`.

  The page's PT-BR switch is separate: it translates the screen and the content into Brazilian Portuguese for reading.
- `settings` is a list of `[label, value]` pairs shown as a table.

## `campaign/party`

`{"members": [{"id": "p1", "name": "Mira", "player": "first name only", "ancestryClass": "Halfling rogue", "level": 1, "hp": 9, "ac": 14, "goal": "...", "backstory": "...", "portrait": "art-key"}], "updated": "2026-01-10"}`

The DM can edit this in the Campaign tab, so read it before writing. `id` must stay stable: threads point to it.

## `campaign/cast`

`{"npcs": [{"name": "...", "role": "...", "thread": "A", "looks": "...", "voice": "...", "wants": "...", "secret": "...", "img": "art-key", "src": "book|wiki|created", "srcNote": "...", "links": [{"to": "...", "pc": false, "how": "..."}]}]}`

Session NPCs with the same `name` show the cast entry's source tag and links.

## `campaign/glossary`

`{"entries": [{"kind": "npc", "title": "Odo Brine", "aliases": ["Odo", "the harbor master"], "ci": false, "text": "md", "looks": "...", "img": "art-key", "canon": "optional source line", "monster": "optional monster-list name"}]}`

- `kind`: `npc`, `place`, `faction`, `creature`, `item` or `term`.
- Every alias (3+ characters) in the page's text becomes a hover word. `ci: true` matches regardless of case and allows plural endings.
- `monster` adds that monster's CR, XP, HP and AC to the card.
- Session NPCs, stat blocks and fight monsters become hover words automatically; the glossary is for everything else. Write hover text as the players' safe knowledge plus short DM notes, never the secret.

## `campaign/threads`

```json
{"threads": [{
  "id": "A", "name": "The Tide Cult", "stage": 1,
  "short": "md", "obvious": "md", "discoverable": "md", "secret": "md",
  "stages": [{"label": "Whispers", "trigger": "...", "visible": "...", "reversal": "..."}],
  "accelerants": "md", "levers": "md",
  "players": [{"pc": "p1", "role": "main", "how": "md"}]
}]}
```

Five stages work best. `stage` is the current one (1-based). `players[].pc` is a `campaign/party` member id; `role` is `main` or `side`. See rule 13 of the prep method for how threads move.

## `campaign/reveals`

```json
{"intro": "optional",
 "reveals": [{
  "id": "bell", "title": "Who rings the bell", "short": "The bell",
  "tags": "Thread A · Mira", "when": "Session 6",
  "belief": "md: what the players will believe",
  "truth": "md: the truth (blurred until the DM clicks)",
  "clues": [{"id": "c1", "n": 2, "text": "md", "fair": "the innocent reading"}],
  "moment": "md", "after": "md", "note": "md"
 }]}
```

`clues[].n` is the session number. In that session the clue shows in a "Plant tonight" box on the Run tab. The DM's ticks are saved in `screen/reveals`.

## `campaign/nodes`

`{"nodes": [{"title": "...", "thread": "A", "levels": "1–3", "situation": "md", "ways": "md", "ifNever": "md", "connects": "md"}], "seeds": [{"level": "1–2", "title": "...", "text": "md"}]}`

`nodes` are ready-made situations; `seeds` are short adventure hooks.

## `campaign/houserules`

`{"rules": [{"id": "inspiration", "title": "Inspiration", "text": "md", "credit": "optional"}]}`

A rule with `id: "crit"` shows the critical-hit control (players only / everyone / off). The choice is saved in `screen/house`.

## `campaign/music`

`{"moods": [{"id": "calm", "label": "Calm", "pt": "Calmo", "url": "https://open.spotify.com/playlist/...", "desc": "optional"}]}`

Only `open.spotify.com` links are shown. The ids `combat` and `boss` are used for the fight-music buttons.

## `campaign/art`

```json
{"items": {
  "port-veyl": {"url": "/_blob/<asset id>", "kind": "map", "cap": "Port Veyl", "alt": "Map of Port Veyl", "credit": "Drawn by the DM"},
  "odo": {"url": "https://...", "kind": "portrait", "cap": "Odo Brine", "credit": "where it comes from"}
}}
```

- `url`: an uploaded asset (`/_blob/...`) or an `https://` link. Anything else is ignored.
- `kind`: `portrait`, `map`, `banner` or `scene`. Items with kind `map` are listed in the Maps tab.
- **`credit` is required in spirit:** say where every picture comes from. Never crop page footers, watermarks or buyer names from a PDF.

## `campaign/monsters`

`{"monsters": [{"n": "Bell Wight", "cr": "3", "xp": 700, "hp": 45, "ac": 14, "dex": 2, "t": "Medium undead"}]}`

These are added to the SRD monster list (a creature with the same name as an SRD monster replaces it). Use them for homebrew creatures and for monsters from the DM's own books. Put only the numbers the screen needs here; the full stat block goes in a session's `stats`.

## `canon/<id>`: the DM's lore

`{"title": "My setting notes: Port Veyl", "source": "My setting notes", "pages": "12–15", "text": "plain text with [p. 12] marks"}`

Ask Claude searches these when the DM asks a question. Split long sources into documents of about 20,000 characters each, by chapter or topic. Keep `[p. N]` marks in the text where pages start, so answers can cite pages. Only the DM's own material goes here, for their private use.

## Written by the page

- `notes/<sessionId>`: `{"text": "general notes", "scenes": {"<section id>": "notes for that scene"}, "session": "<id>", "at": "ISO time"}`. **The DM's notes are canon** after a session.
- `live/<sessionId>`: `{"sections": [ {section fields..., "after": "<section id>", "from": "the DM's note", "wf": "<section id>:<whatif index>"} ], "seen": {}, "session": "<id>"}`: scenes the DM added during play (prepared what-ifs or Claude-written detours).
- `screen/house`: `{"critMode": "players|everyone|off"}`.
- `screen/reveals`: `{"done": {"<reveal id>:<clue id>": true, "<reveal id>:revealed": true}}`.
- `screen/combat`: the initiative tracker. `screen/party`: party levels for the encounter builder.
- `i18n/<collection>-<id>-pt`: `{"hash": "...", "data": {...}, "lang": "pt-BR"}`. This is a translated copy of a document, kept until the document changes. Delete it to force a new translation.

## Adding an interface language

The buttons and labels are English in the page source. `app/i18n-pt.js` maps each English label to Brazilian Portuguese, and `L('English', 'Português')` in the source covers labels built in code. To add another interface language, add a word list like `app/i18n-pt.js` and extend the language switch and the `L()` helper. Campaign content does not need this: it is written in the DM's language (`languages.content`).
