# DM screen

A private, phone-friendly **Dungeon Master's screen** for D&D 5e campaigns, plus a **prep method** that Claude follows to help you run them. You set it up by talking to Claude. You don't need to write code.

What you get:

- **Your sessions, scene by scene.** Read-aloud boxes sit exactly where you say them. Each scene has DM tips, "what if the players..." detours, and a notes box per scene.
- **NPC cards** with looks, voice and what they want. Hover any name in the text for a quick card.
- **An encounter builder** with the 334 monsters from the 5e SRD (plus your own), and an **initiative tracker**.
- **Reveals**: plan a twist, plant clues session by session, and keep the truth blurred on screen until you click.
- **Threats that grow** when the players ignore them, with what the players can notice.
- **Ask Claude**: a question box that knows your campaign, and writes a new scene on the spot when the players go somewhere unplanned.
- **Any language**: Claude writes your campaign in the language of your table. The buttons come in English and Brazilian Portuguese.

Your campaign is saved in **your own private copy** of the screen on claude.ai. Nothing about your campaign goes into this repository.

## How to start

You need a [claude.ai](https://claude.ai) account with access to Claude Code on the web.

1. Go to [claude.ai/code](https://claude.ai/code).
2. Start a new session and pick this repository. If you want to change the screen itself, fork it first and pick your fork.
3. Type: **set up my campaign**

Claude walks you through it one step at a time: your setting, the language you play in, your players' characters, your house rules, a first threat and a first twist. Then it builds and publishes your screen, fills it, and writes your first session. It takes about 20–40 minutes, and you can stop and come back.

## Using it

Come back to Claude Code (this repository) whenever you need to. Just say what you want, for example:

| Say | What happens |
| --- | --- |
| "Here's Ana's character: ..." | Adds the character and weaves their backstory into the campaign |
| "Here are my setting notes" / attach a PDF of a book you own | Loads your lore so Claude follows it exactly |
| "Prep session 3" / "Change the tavern scene" | Writes or revises a session |
| "We played last night" | Reads your notes on the screen, updates the campaign, moves the threats and preps the next session |
| "Update my screen" | Rebuilds the page from this repository; your campaign stays |

At the table, open your screen on your phone or laptop. Tap a mood for music, tick clues as you plant them, add monsters to the tracker, and type notes as you go. Claude reads those notes afterward.

## The method

Claude follows a set of prep rules learned from running a real campaign with a new DM. For example: never tell players what their characters feel, ask them instead; a failed roll never hides a character's personal hook; build a belief over a few sessions, then break it; give every player a moment. All the rules are in [`CLAUDE.md`](CLAUDE.md).

## Privacy

- Your screen is **private** by default. Don't share its link with your players: it holds your secrets, and anyone who can open the page can read its data.
- Your campaign, notes and any books or notes you share are stored only in your screen on claude.ai, never in this repository.
- Only share books and art you own, for your own game.

## For developers

- The page is `app/dm-screen.src.html` (with `app/i18n-pt.js` for Portuguese labels). Build it with `python3 tools/build.py`, which writes `dist/dm-screen.html`.
- `python3 tools/check.py` checks campaign documents before they're written.
- The data the page reads is documented in [`docs/data-model.md`](docs/data-model.md).
- No campaign or setting content belongs in this repository.

## License and credits

- Code: [MIT](LICENSE).
- The monster list in `app/srd-monsters.json` is from the System Reference Document 5.1 by Wizards of the Coast LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode). See [`NOTICE`](NOTICE).
- This project is unofficial and not endorsed by Wizards of the Coast. Dungeons & Dragons and D&D are trademarks of Wizards of the Coast LLC.
