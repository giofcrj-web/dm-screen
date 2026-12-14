---
name: add-lore
description: Load the DM's own setting material (their notes, a book they own, wiki pages they paste) into their screen's private lore store, so Claude and the Ask Claude box follow it. Use when the DM shares lore, a setting PDF, notes, or says "follow my book".
---

# Add lore sources

The DM's lore goes into their **own screen's database** (`canon` collection) for their **private** campaign. It never goes into this repository.

1. **Ask what it is**, and confirm it's their own material or a book they own, for their private use. Ask where it ranks: when two sources disagree, which one wins? Record the order in `campaign/overview.sources` (first wins) and any rule in `overview.loreNote`, for example "the book wins over the wiki". Also record what comes after the campaign's in-game date: those events have not happened yet.
2. **Extract the text.**
   - PDF: extract the text page by page and put a `[p. N]` mark where each printed page starts. Check how the PDF's page numbers map to the printed numbers.
   - **Remove** headers, footers, watermarks, buyer names, order numbers and page furniture. Never store them.
   - Pasted or text files: keep headings; add `[p. N]` marks if there are pages.
3. **Split** into documents of about 20,000 characters, by chapter or topic, each `{"title": "Source: chapter or topic", "source": "Source name", "pages": "12–30", "text": "..."}`. Use stable ids like `mybook-ch03`.
4. **Write** them with one `ArtifactData` `batch`. Then add **glossary entries** for the key people, places, factions, gods and items the campaign will use (`campaign/glossary`, with a short player-safe `text`, `looks` where known, and `canon` naming the source and page).
5. **Pictures** (optional): book art can be cropped for the DM's private screen. Leave out page footers, watermarks and any personal names. Upload each crop as an asset, add it to `campaign/art` with a `credit` naming the source and page.
6. **Tell the DM** what was loaded (titles and page ranges, not the text), and that Ask Claude now searches it. Don't quote large parts back in chat.

From now on, follow rule 14 of the prep method: search the lore before writing about any named person, place, faction, god, item or creature, and follow it exactly.
