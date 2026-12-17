---
name: language-anki
description: Language Flashcards — create, audit, repair and split language-learning flashcards in any natural language using active recall, spaced repetition, practical grammar, sentence mining, realistic scenes, vocabulary, audio and strict one-target design. Output as plain text, table, CSV/TSV or Anki-ready drafts. Use for card drafts, lesson material and review.
metadata:
  version: "2.0.1"
---

# Language Flashcards — universal language flashcard skill
Read [the universal rules](../../../LANGUAGE_LEARNING_RULES.md) and relevant [example scenes](../../../EXAMPLE_SCENES.md). For evidence and limits see [How learning works](../../../research/HOW_LEARNING_WORKS.md) and the [practice benchmark](../../../research/PRACTICE_REVIEW.md). With the standalone MCP use get_anki_rules and get_example_scenes; without MCP apply the same rules directly. No language profile is required. Set target language, explanation language, level, dialect, script, known words, existing cards, source and learning goals. If these are missing use explicit assumptions or flag blockers, never invent course coverage.

## Hard gates (R1–R10)

- **R1 — One target:** One independently assessable retrieval operation per card: cue → response → grading criterion.
- **R2 — Keep it short:** Answer: 2–3 seconds. Entire card: max. 10 seconds. Usually 1–2 lines; max. 4.
- **R3 — Clear prompts:** One intended answer; no trivia, tricks, yes/no or unnecessary jargon.
- **R4 — Use the language:** Ask what to say, understand or where to place a form — never just the name of a grammar rule.
- **R5 — Active recall:** Recall before reveal; correct feedback afterward. No answer leakage. Aim for achievable challenge; teach again if recall repeatedly fails.
- **R6 — Useful context:** One short, natural example with predominantly known words; gloss incidental unfamiliar words only if they add no tested burden. Respect stricter project profiles.
- **R7 — Separate skills:** Train recognition and production as needed; grammar pattern and usage separately; hearing and speaking separately.
- **R8 — Focused contrasts and audio:** Exactly two items per comparison; one difference. Verified audio, labeled controls; listening before recall, speaking reference afterward.
- **R9 — Spaced repetition and repair:** Let your flashcard app (e.g. Anki) schedule reviews; Again for forgotten answers. Diagnose recurring failures early; mandatory review after 20 encounters at 0% success.
- **R10 — Protect the deck:** Preserve note IDs where possible; no unauthorized imports, deletes, moves or scheduling changes.

For R6/R8: a true contrast pair may have two examples; separate example sentences onto new lines. Use simple mouth cues, no IPA by default, one speaker per card by default, and never invent audio or IDs. For R9: Hard only for correct but effortful recall; investigate prerequisites, ambiguity, interference and overload before repeating a failing card. The 10-second limit is a project design rule, not a universal scientific threshold.

## Learning design: understand → retrieve → transfer

- Before drafting, identify what the learner should be able to do in real life, and the precise retrieval direction (cue and response modality). Teach unfamiliar content with a brief worked example first.
- Acquisition: provide level-appropriate support without revealing the tested answer. Automation: gradually fade unnecessary cues and practice the intended response. Transfer: vary familiar contexts and verified speakers across cards or exercises only when useful. These phases are optional design distinctions, not a requirement to generate three cards.
- Link related operations using concept_id; keep spelling, sound-to-form, sound-to-meaning, speaking, interpretation and production independently gradable. A familiar card is not proof of fluency.
- Establish new forms before deliberately contrasting confusable ones; don't interleave all unfamiliar words by default. Prefer targeted discrimination to long comparisons.
- Keep longer explanations, self-explanation, dialogue, extended writing and novel transfer exercises outside the timed SRS review. Do not prescribe more cards when real language practice is what is missing.

Evidence: A = robust principle (R5 retrieval/feedback, R9 spacing; R7 task matching); B = supported application (R1/R3/R4/R6/R7/R8); C = chosen implementation (exact timings, one-target/example/pair counts, repair cutoff, terminology policy); O = operational (R10). Do not describe the exact thresholds as experimentally proven. All ten design gates remain in force.

## Choose a card type
- vocabulary_recognition / vocabulary_production: one meaning or form, meaningful directions.
- listening / pronunciation: distinguish sound→meaning, sound→form and form→spoken production. Playback before recall for listening, after spoken attempt for pronunciation. Vary speakers across later exercises within the selected profile, never violate its voice constraints.
- grammar_pattern / grammar_usage: two core cards per new structure. Optional grammar_application for a distinct constrained completion.
- spelling, collocation, phrase, sentence_comprehension: one target appropriate to learning goal.
- minimal_pair / contrast: exactly two items, only distinguishing feature on answer. Verify true phonetic contrast.
- For an unlisted language, use the same framework and validate local script, register, dialect and morphology; never force another language's rules.

## Authoring workflow
1. Understand source, identify scene, intended real-world response and prerequisites. Teach first if unfamiliar; decide acquisition, automation or transfer.
2. Choose high-utility retrieval operation, check duplicates/existing companions and competing forms. Add only cards that serve the learner's goals.
3. Formulate prompt and answer, separate corrective feedback; use one primary new target in comprehensible context. Define valid alternative answers; fade redundant support.
4. Check language accuracy, natural usage, timing, semantic atomicity, answer leakage, prerequisite words, minimal-pair phonetics, audio and IDs. Run validate_anki_cards for lint if available; otherwise perform the checklist manually. For failed cards check comprehension, ambiguous cues, missing prerequisites, load, interference and skill mismatch before adding repetitions. Fix and disclose blockers; a lint pass is not approval.
5. Return reviewable flashcards in the requested format — plain text, table, CSV/TSV, draft JSON or Anki-ready draft; inspect the real import format before any explicitly authorized TSV or package. Don't perform import by default.

## Draft contract (not import schema)
Each object: concept_id (local grouping), card_type, learning_target, front, back. Optional learning_phase (acquisition/automation/transfer), retrieval_operation (cue → response), example (feedback), examples_known (verified only), accepted_answers, source, existing_note_id (verified only), audio (voice, label, placement front/back, asset, asset_verified, optional combined/pause_seconds), items (exactly two for contrasts). Include the target/support language in task context; no fixed language for text. For an audio-only prompt use a neutral playback label without revealing target. If a profile or source requires special rules, apply them only to that task.

For the legacy Mandarin deck use its [archived course-specific profile](../../../profiles/mandarin-original-skill.md), including strict known-vocabulary requirements, along with its strict direction coverage, Pinyin in grammar prompts, voices Alice/Jessica, 0.6-second pause and tone-number contrast format. These are not universal requirements. Other languages may need gender/article, suffix, register, script or tone practice; examples are illustrations, not a closed list of supported languages.

Final question: What concrete thing can the learner now understand, say, hear or write better? If the answer is merely a linguistic term, reject the card.
