---
name: language-anki
description: Language Flashcards — create, audit, repair and split language-learning flashcards in any natural language using active recall, spaced repetition, practical grammar, sentence mining, realistic scenes, vocabulary, audio and strict one-target design. Output as plain text, table, CSV/TSV or Anki-ready drafts. Use for card drafts, lesson material and review.
metadata:
  version: "2.0.0"
---

# Language Flashcards — universal language flashcard skill
Read [the universal rules](../../../LANGUAGE_LEARNING_RULES.md), [example scenes](../../../EXAMPLE_SCENES.md), and [practice benchmark](../../../research/PRACTICE_REVIEW.md). Through MCP call get_flashcard_rules and get_example_scenes. No language profile is required. Set target language, explanation language, level, dialect, script, known words, existing cards, source and learning goals. If these are missing use explicit assumptions or flag blockers, never invent course coverage.

## Hard gates (R1–R10)

- **R1 — One target:** One independently assessable fact or language skill per card.
- **R2 — Keep it short:** Answer: 2–3 seconds. Entire card: max. 10 seconds. Usually 1–2 lines; max. 4.
- **R3 — Clear prompts:** One intended answer; no trivia, tricks, yes/no or unnecessary jargon.
- **R4 — Use the language:** Ask what to say, understand or where to place a form — never just the name of a grammar rule.
- **R5 — Active recall:** Recall before reveal; correct feedback afterward. Recognition after reveal does not count as recall. No answer leakage.
- **R6 — Useful context:** One short, natural example using known words; choose realistic situations.
- **R7 — Separate skills:** Train the response needed in real life: recognition and production as needed; grammar pattern and usage separately; hearing and speaking separately.
- **R8 — Focused contrasts and audio:** Exactly two items per comparison; one difference. Verified audio, labeled controls; listening before recall, speaking reference afterward.
- **R9 — Spaced repetition and repair:** Repeat genuine recall across sessions; let your flashcard app (e.g. Anki) schedule reviews. Again for forgotten answers. Review cards after 20 encounters at 0% success.
- **R10 — Protect the deck:** Preserve note IDs where possible; no unauthorized imports, deletes, moves or scheduling changes.

For grammar pattern/usage cards, keep the short transferable rule or function as the main answer and the concrete example in the separate gray example box. For R6/R8: a true contrast pair may have two examples; separate example sentences onto new lines. Use simple mouth cues, no IPA by default, one speaker per card by default, and never invent audio or IDs. For R9: Hard only for correct but effortful recall; investigate prerequisites, ambiguity, interference and overload before repeating a failing card. The 10-second limit is a project design rule, not a universal scientific threshold.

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
4. Check language accuracy, natural usage, timing, semantic atomicity, answer leakage, prerequisite words, minimal-pair phonetics, audio and IDs. Run validate_flashcards for lint. Fix and disclose blockers; a lint pass is not approval.
5. Return reviewable flashcards in the requested format — plain text, table, CSV/TSV, draft JSON or Anki-ready draft; inspect the real import format before any explicitly authorized TSV or package. Don't perform import by default.

## Draft contract (not import schema)
Each object: concept_id (local grouping), card_type, learning_target, front, back. Optional example (feedback), examples_known (verified only), accepted_answers, source, existing_note_id (verified only), audio (voice, label, placement front/back, asset, asset_verified, optional combined/pause_seconds), items (exactly two for contrasts). Include the target/support language in task context; no fixed language for text. For an audio-only prompt use a neutral playback label without revealing target. If a profile or source requires special rules, apply them only to that task.

For the legacy Mandarin deck use its archived course-specific profile in profiles/mandarin-original-skill.md, with its strict direction coverage, Pinyin in grammar prompts, voices Alice/Jessica, 0.6-second pause and tone-number contrast format. These are not universal requirements. Other languages may need gender/article, suffix, register, script or tone practice; examples are illustrations, not a closed list of supported languages.

Final question: What concrete thing can the learner now understand, say, hear or write better? If the answer is merely a linguistic term, reject the card.

## Deck-inspired exemplar selection
Before creating grammar cards, consult the deck-inspired section of EXAMPLE_SCENES.md and the focused benchmark in research/PRACTICE_REVIEW.md. Use original examples: one form in a cloze, one meaning in context, one position, one highlighted correction, or one collocation. Use Kaishi-like focus and optional context; course-sequenced grammar like Jlab/Bunpro; KOFI-like one-form inflection drills. Never reproduce their content or equate rating counts with quality. Keep explanations separate, permit genuine alternative answers, and replace any sample's explicitly marked rejected/ambiguous wording before producing a card.
