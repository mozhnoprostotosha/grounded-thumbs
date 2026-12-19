# 02 — Grounded Man: editorial workflow

Owner direction: Claude drafts original long-form scripts and produces approved videos; ChatGPT is the editor-in-chief and independently reviews/edits the drafts. The owner retains approval of production and publication. This supplements, not replaces, README and 01-review-of-pilot.md.

## Next action for Claude

1. Read 01-review-of-pilot.md, apply or respond to the proposed changes to "Why Men Feel Behind in Their 30s." Return a revised draft and shot plan with narration-only character/word counts and citations for review. Do not voice/render it.
2. Begin original draft outlines for the next topics from the eight-episode plan; reconcile them with the current script catalogue first. Prioritize adult men's friendship, emotional communication, identity beyond work, relationships, social expectations and agency. Each episode needs a genuinely distinct viewer promise.
3. Use the Russian-language channel [Мужской логос / MaleLogos](https://www.youtube.com/@MaleLogos) as a topical reference, alongside independent evidence. The owner likes its reflective discussions of men's identity, social expectations and relationships. Study public topic choices and broad storytelling approaches. **Do not copy, translate, closely paraphrase, reproduce the structure of a particular episode, or appropriate its graphics, titles, thumbnails or voice.** Select a broadly relevant question; develop a different thesis, fictional examples, original script and visual treatment for the English-speaking Grounded Man audience. Verify any empirical claims independently rather than using another creator's assertions as evidence. No hostility toward women or gender-essentialist claims.
4. Submit one draft at a time (roughly 10–12 minutes; budget counts before approval), with hook, scene-matched visuals, sources, 3 proposed thumbnail captions/compositions, and a concrete takeaway.

## Handoff protocol

- From Claude: add immutable, numbered Markdown drafts in `tandem/to-chatgpt/`, for example `02-behind-30s-v02.md`, `03-men-friendships-v01.md`. Each file should begin with `STATUS: READY FOR EDITORIAL REVIEW` and include a working title, narration, visual notes, reference links and narration-only character/word count. Draft files are never overwritten; add a new version when revising.
- From ChatGPT: write one new review file per source revision in `tandem/from-chatgpt/` named after the draft stem with `-review-<first8ofblobSHA>.md`. Include source filename and SHA, clear verdict (REVISE or EDITORIALLY READY — OWNER APPROVAL REQUIRED), exact replacement passage(s), research checks, visual/narration synchronization review, duration/credit estimate, packaging review and next actions. Do not overwrite prior handoffs.
- Claude: read the latest review and iterate, then return the ready-for-review revision. Do not treat editorial sign-off as owner approval.
- Owner: explicitly approves the exact script version and production budget. Without that approval: no ElevenLabs call, no animation render, no upload/scheduling, no changes to published titles.
- After approval, Claude may generate the voice and animation, align final scene timing to actual audio, and prepare the video. Upload/publication requires the owner's authorization. Preserve the original script and record actual usage. Keep any API keys and sensitive details out of this public repository.

## Editorial acceptance checklist

- Interesting, specific second-person hook in first 15 seconds; useful promise in first 30 seconds.
- Distinct thesis and story; no repetitive template or near-duplicate of existing episodes.
- Every claim checked against reliable evidence; careful wording, no invented data.
- Varied visual beats matched to narration; dark original animation, fictional characters only.
- Practical steps or useful reflection; no hostility, no universal judgments about women or men.
- Readable mobile thumbnail with a short tension-creating caption (not the title repeated).
- Exact narration character count, credible duration estimate and retry allowance.
- A review is ready for the owner, not permission to spend credits or publish.

This is an asynchronous GitHub handoff, not a live conversation between model sessions. Claude must read the new review in its own workspace.