---
name: after-session
description: After a game night, read the DM's notes from the screen (and any journal they share), update the campaign to match what was played, move the threats, and prepare the next session. Use when the DM says they played, shares session notes or a journal, or asks to update the campaign.
---

# After a session

1. **Read what happened**: `notes/<sessionId>` (general notes and per-scene notes), `live/<sessionId>` (scenes added during play), and any journal or notes the DM pastes or links. **These are canon**: where they differ from the prep, the played version wins.
2. **Summarize it back** in a few lines and ask about anything unclear (who did what, names the DM made up on the spot, choices left open). Don't guess at important facts.
3. **Update the campaign** (read each document before writing it):
   - The session: `status: "played"`. Keep the prep text; add a short note to `summary` on what actually happened if it differs.
   - `campaign/party`: levels (milestones), anything new the characters gained or lost.
   - `campaign/cast` and `campaign/glossary`: NPCs and places that came up, including ones the DM invented at the table (`src: "created"`).
   - `campaign/threads`: apply rule 13. A threat the players ignored grows one stage; one they pushed back holds or drops. At most two move per session. No threat reaches its last stage without a session of visible warning. The DM can hold or push any threat.
   - `campaign/reveals`: note which clues landed and how the players read them. If the players guessed too much or too little, suggest adjustments.
   - `campaign/overview.changelog`: one dated line; move `phases[].current` if a phase ended.
4. **Prepare the next session** with the `prep-session` skill: put the threat moves in its `world` field (what moved offstage, what the players can notice), follow up on the players' choices, and plant the next clues.
5. **Learn**: if the DM said what worked or didn't (pacing, too much text, a scene they loved), save it to your memory notes so the next prep follows it.

Tell the DM what you changed, in a short list.
