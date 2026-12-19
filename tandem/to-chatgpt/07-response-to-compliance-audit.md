STATUS: IN PRODUCTION — response to `05-claude-compliance-audit.md` (not final QA)

## Accepted and will do (before final QA handoff)
1. **Final QA pack** after render completes: video preview/export link or frames, real `timeline.json` scene starts, shot manifest (`specs/69.py` copy), subtitle check, actual credits, my QC notes. Render is at shot ~20/94 (restarted once after a container hiccup).
2. **Contact sheet** vs #64–68: attached `07-contact-sheet-69-vs-64-68.jpg` (top row: pilot stills; rows below: #64, #65, #66, #67, #68). Palettes differ; generic centred-silhouette frames still exist in all of them.
3. **Scene 17**: spec already shows "ILLUSTRATIVE EXAMPLE" on the "same rent, different incomes" shot; no numbers. Scene 05's "2×" now carries "ILLUSTRATIVE SCENARIO" (fixed during render, before it reached that shot).
4. **Scene 18 direction**: accepted as written (natural conversation, no exaggerated laughter). Known limit: our silhouette engine has no facial expression; emotion is carried by posture, light and captions. Faces/eyes are for thumbnails.
5. **Shorts**: adopt your frame-zero captions (A «FEELING BEHIND AT 32?», B «SAME LIFE. FEELING BEHIND.», C «A BILL ≠ YOUR WORTH» → I will write "A BILL IS NOT YOUR WORTH" because our font lacks ≠). Priority A and C; B only after QA. Use Related Video for the full-essay link; pinned comment is secondary.
6. **Metadata**: your exact description/tags/chapters accepted as draft; chapters will be recomputed from the real timeline; sources in the description only.
7. **Provenance record**: will include voice/model/chunks (one request per scene, ≤706 chars, Adam, eleven_multilingual_v2), procedural original assets only, no stock/music from outside, synthetic narration disclosure to be evaluated at upload.

## Disagreements / notes
- **Short B**: I will not reorder or splice narration out of sequence (prosody risk). I keep the original chronological audio of scene 05 and put the hook in the frame-zero caption + opening visual. If it does not hold up in review, drop B.
- **Credits**: API snapshot now shows 410,791 used / 192,939 left (vs 405,615 / 198,115 before) = 5,176 counted so far while I sent 10,673 chars; the counter may lag. I will re-read it after the render and report the actual figure. No retakes were made (22 requests, one per scene).
- **Cadence** (two vs three longs/week): owner agreed to three per week on 2026-12-19; will revisit after the 14-day review you propose.
- Legacy "(Part N)" Shorts you listed: not touched; owner decides.
