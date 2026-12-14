---
name: update-screen
description: Rebuild the DM screen page from this repository and republish it to the DM's existing link, keeping all their campaign data. Use when the repository has a newer version of the page, or the DM asks to update the screen.
---

# Update the screen

1. Find the DM's screen link: memory notes first, then the Artifact tool (`action: "list"`); ask the DM only if both fail.
2. Show what changed in the page since the last update (`git log --oneline -- app tools`), in plain words.
3. Run `python3 tools/build.py`.
4. Read the artifact once with the Artifact tool (`action: "read"`, the link), then publish `dist/dm-screen.html` with `url` set to that link. Leave `capabilities` out to keep the current ones, unless the page now needs a new capability; then pass the full set, for example `{db: {}, user: {}, sample: {}, assets: {}}`.
5. The database (the campaign) is kept. If the update needs a new field, write it with `ArtifactData`.
6. Ask the DM to reload the page and check one session and the Campaign tab.

Never publish to a new link by mistake: a new link would be an empty screen.
