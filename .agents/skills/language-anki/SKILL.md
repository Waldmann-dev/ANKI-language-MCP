---
name: language-anki
description: Create, audit, repair and split language-learning Anki cards in any natural language using active recall, spaced repetition, practical grammar, sentence mining, realistic scenes, vocabulary, audio and strict one-target design. Use for card drafts, lesson material, TSV planning and review.
metadata:
  version: "2.0.0"
---

# Universal language Anki skill
Read [the universal rules](../../../LANGUAGE_LEARNING_RULES.md), [example scenes](../../../EXAMPLE_SCENES.md), and [practice benchmark](../../../research/PRACTICE_REVIEW.md). Through MCP call get_anki_rules and get_example_scenes. No language profile is required. Set target language, explanation language, level, dialect, script, known words, existing cards, source and learning goals. If these are missing use explicit assumptions or flag blockers, never invent course coverage.

## Hard gates
Exactly one assessable retrieval target. Answer readable in 2–3 s, total prompt/recall at most 10 s, usually 1–2 lines and never over 4. No yes/no, trivia, technical grammar-name questions or multi-item lists. Use short real situations and natural language; grammar is about position/form and meaning/use, not labels. Hide answers until attempt. Feedback includes at most one known-word example, except a true contrast pair. Two comparisons only. Clear mouth cues and accurate audio; no IPA by default. Separate audio recognition and spoken production. Do not invent audio/IDs. Preserve note IDs where possible; no unauthorized import/delete/move/reorder/reset. After 20 encounters at 0% check card and prerequisites.

## Choose a card type
- vocabulary_recognition / vocabulary_production: one meaning or form, meaningful directions.
- listening / pronunciation: one sound, word, or interpretation; playback before recall for listening, after spoken attempt for pronunciation.
- grammar_pattern / grammar_usage: two core cards per new structure. Optional grammar_application for a distinct constrained completion.
- spelling, collocation, phrase, sentence_comprehension: one target appropriate to learning goal.
- minimal_pair / contrast: exactly two items, only distinguishing feature on answer. Verify true phonetic contrast.
- For an unlisted language, use the same framework and validate local script, register, dialect and morphology; never force another language's rules.

## Authoring workflow
1. Understand source, identify scene and communicative intent, introduce prerequisites.
2. Choose high-utility target, check duplicates/existing companions.
3. Formulate prompt and answer, separate feedback; use a single known-context target in mined sentences. Define valid alternative answers.
4. Check language accuracy, natural usage, timing, semantic atomicity, answer leakage, prerequisite words, minimal-pair phonetics, audio and IDs. Run validate_anki_cards for lint. Fix and disclose blockers; a lint pass is not approval.
5. Return reviewable draft JSON or table; inspect real import format before any explicitly authorized TSV or package. Don't perform import by default.

## Draft contract (not import schema)
Each object: concept_id (local grouping), card_type, learning_target, front, back. Optional example (feedback), examples_known (verified only), accepted_answers, source, existing_note_id (verified only), audio (voice, label, placement front/back, asset, asset_verified, optional combined/pause_seconds), items (exactly two for contrasts). Include the target/support language in task context; no fixed language for text. For an audio-only prompt use a neutral playback label without revealing target. If a profile or source requires special rules, apply them only to that task.

For the legacy Mandarin deck use its archived course-specific profile in profiles/mandarin-original-skill.md, with its strict direction coverage, Pinyin in grammar prompts, voices Alice/Jessica, 0.6-second pause and tone-number contrast format. These are not universal requirements. Other languages may need gender/article, suffix, register, script or tone practice; examples are illustrations, not a closed list of supported languages.

Final question: What concrete thing can the learner now understand, say, hear or write better? If the answer is merely a linguistic term, reject the card.
