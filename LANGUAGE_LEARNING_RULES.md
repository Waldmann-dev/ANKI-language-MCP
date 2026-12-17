# Language Flashcards: universal authoring standard for language learning
Version 2.1 — 2026-12-17

Any natural language, with or without a dedicated profile. Set target language, explanation language, variety, level, script, course and learned prerequisites for each task. Do not silently default to Mandarin or English. Language-specific constraints override defaults only when supplied or explicitly selected.

## 1. Mandatory design gates (R1–R10)
- Exactly one independently assessable retrieval operation per card (R1): specify cue, intended response and assessment criterion. A meaningful lexical chunk can be one unit. Split unrelated facts or requests.
- Answer readable in 2–3 seconds; reading and recall at most 10 seconds for ordinary cards. Usually 1–2 lines; no more than 4. These are editorial rules, not experimentally established universal thresholds. Longer free speaking/writing belongs outside this deck.
- Clear concrete prompt, one intended answer (accept explicitly equivalent variants). No trivia, trick questions, yes/no questions, or recall of grammar jargon, names of rules, linguistic classifications or category counts. Technical terms may be metadata, not language-learning targets.
- Ask what to say, understand, hear, distinguish, spell or place in a sentence. Teach a structure before testing it. Teach or demonstrate unfamiliar material before testing it; do not make unsupported guessing the default.
- Active recall before reveal, with correct feedback afterward (R5). Aim for achievable challenge, not maximal difficulty; if recall fails, show the correct form and rebuild prerequisites. Avoid hints revealing the tested answer; the target form is legitimate input for comprehension, not production.
- One natural short example per card unless the two examples are themselves the contrast; examples are not extra assessed tasks. Separate examples from the short answer, translate when useful, use predominantly learned vocabulary; a glossed incidental word is acceptable only if it creates no additional recall burden. Explicit strict known-vocabulary profiles remain strict. Two example sentences on separate lines; word pairs may use a dot separator.
- Compare exactly two items, one feature. Minimal pairs differ in only one relevant sound dimension; feedback gives only the distinguishing feature or identification appropriate to the task. Use verified audio, no unsupported equivalences.
- Pronunciation: clear everyday mouth/air/voice cue, familiar-language comparison only when accurate, target-language audio; no IPA/jargon by default. Separate hearing from speaking. A listening stimulus plays before recall; speaking reference after the attempt. Label playback, hide revealing filenames; one speaker per card by default. Once a sound is established, vary verified speakers and contexts across separate cards or listening exercises when transfer is needed. Voice allowlists and pauses are deck-specific.
- Preserve existing IDs for equivalent edits, reuse one ID when splitting where possible. No silent deletes, moves, scheduling changes or imports. Inspect the actual target schema before generating TSV/APKG. Record deletion proposals for approval.
- Review recurring failures early; at 20 encounters with 0% success, mandatory review: check comprehension, ambiguity, prerequisites, overload, interference, incorrect audio or difficulty. This is a practical threshold, not proof the card alone caused failure.

## 2. How language knowledge is distributed
A pedagogical network, not an anatomical map. Language ability depends on relationships among sound, script, meaning, morphology, syntax, phraseology, pragmatics and fluent processing.

| Target relationship | Retrieval task |
|---|---|
| Written form → meaning | Reading / vocabulary recognition |
| Meaning or situation → form | Vocabulary and phrase production |
| Audio → meaning | Listening comprehension |
| Audio → form or sound category | Phonological decoding / discrimination |
| Notation or word → speech | Pronunciation |
| Sound or meaning → spelling | Writing where useful |
| Situation → grammatical position/pattern | Structure |
| Intent → appropriate construction | Grammar usage / pragmatics |
| Sentence → interpretation | Understanding grammar in context |
| Partial utterance → one missing form | Constrained grammar or collocation |
| Familiar context → natural response | Short functional phrase |

Course → unit → scene → concept → retrieval target. Link concepts with tags/metadata rather than testing their labels. One note may generate several cards, but each card tests one direction. Explicitly identify cue modality → response modality and the real-world task. Link related cards via concept_id; do not assume success transfers automatically between directions. Do not mistake knowledge of a translation for spontaneous conversational ability.

## 3. Card selection and learning phase

**Acquisition:** explain a new structure or sound with a worked example first; then test a single supported operation. Support may clarify the cue, not reveal the answer. **Automation:** fade unnecessary hints as competence grows, practice the actual response under concise cues. **Transfer:** if the learner cannot apply a known target in a new situation, vary familiar contexts or speakers across cards or exercises; add cards only when they address a distinct need. These are flexible instructional phases, not three mandatory cards per concept. Keep ordinary cards within R2; longer explanations, conversation and writing exercises belong outside timed reviews.


Vocabulary: train receptive and productive directions when both are learning goals. Prefer one meaning per card. For beginners in a comprehensive deck, plan both directions and relevant hearing/speaking; for input-focused mining, recognition first can be efficient, then add production for important active items. Do not force four cards for every word already mastered or irrelevant to the goal. Pronunciation is a distinct skill. Writing/character recall is optional according to goals. Check existing cards for companions.

Grammar: two core cards per genuinely new construction: (1) position/pattern or form, (2) meaning/use or interpretation. Optional third card is a constrained completion, transformation or repair targeting one operation; do not generate full grammar tables as answers. Morphology (case, agreement, tense, suffix) gets a small inflection-in-context task, not a terminology quiz. Separate exceptions only when necessary. Explicit instruction can be useful; keep linguistic labels as optional explanatory metadata rather than retrieval targets for this language-use skill. When similar forms compete, first establish their meaning separately, then test one discriminating choice in a specific context. Do not mix every unfamiliar vocabulary set by default.

Sentence mining: select a short authentic line from a text/dialogue the learner understood. One new target (roughly i+1, an authoring heuristic, not a measured law); familiar context, one sense; trim extraneous text without changing meaning. Include source/timestamp only in metadata. If a sentence contains several new targets, teach prerequisites or extract separate cards. No blanket translation of complex sentences or every word in a source.

Use image→word for unambiguous concrete nouns/actions when relevant; avoid decorative pictures, culturally ambiguous images and answer-revealing text. Use target-language definitions at an appropriate level, bilingual glosses when clearer. A short L1 gloss is not a failure of immersion.

## 4. Scene-first workflow
1. Establish target language, support language, learner level, dialect, goal, source and learned vocabulary. If unknown, mark drafts and assumptions; no claim of import-readiness.
2. Select a realistic situation (ordering, commuting, messaging, meeting, asking for help, appointments, work, stories) and identify the communicative intent.
3. Identify the useful new word, construction or sound; map it to individual retrieval targets. Prioritize frequency, course relevance and personal need. Frequency alone is not enough.
4. Choose cue modality and direction. Keep the scene short; a scenario is not an excuse for a long question.
5. Produce draft front/back, one feedback example, accepted equivalents, source, any audio plan and prerequisite checks. Optionally annotate learning_phase (acquisition/automation/transfer), retrieval_operation, and related concept IDs outside the card face.
6. Run formal lint and semantic review: correctness, naturalness, regional variety, exact retrieval target, ambiguity, timing, answer leakage, known words, audio identity/order and companion coverage.
7. Repair violations; report blockers, do not claim readiness until verified. User approves actual edits/import. Maintain IDs and positions.

See EXAMPLE_SCENES.md for concrete patterns in several languages and a recipe for unlisted languages.

## 5. Evidence and limits

See [How learning works](research/HOW_LEARNING_WORKS.md) for the Deep Research synthesis, effect sizes, publication links and source-access limits.

| Rule | Evidence status |
|---|---|
| R1 one retrieval operation | B/C — cognitive load and diagnostic grading; exact one-target policy is a heuristic |
| R2 speed and length | C — project UX limits, not scientific thresholds |
| R3 clear prompts | B — manageable load and unambiguous grading |
| R4 practical language | B/C — task-specific transfer; no-terminology policy |
| R5 active recall and feedback | A — robust empirical support |
| R6 context and prior knowledge | B/C — supported principle, exact example count a heuristic |
| R7 distinct retrieval directions | A/B — task-specific transfer; card counts depend on goals |
| R8 contrasts and audio | B/C — phonetic training supported; exact pair size and voice policy chosen |
| R9 spacing and repair | A/C — spacing robust, repair threshold heuristic |
| R10 deck protection | O — data integrity |

A = robust empirical principle; B = supported application/context dependent; C = chosen design heuristic; O = operational protection. Mixed labels distinguish evidence for a principle from its exact implementation. All ten remain authoring policy.

Retrieval practice and distributed practice have strong evidence; combining them across sessions is often called successive relearning. Recall should require a real attempt, not visual familiarity. Correct feedback after a mistake matters. Timing depends on learning history and retention horizon; there is no universal 1–3–7-day schedule. FSRS is a scheduler, not a card designer. Again = incorrect or not recalled; Hard = correct with effort. Desired retention 90% is a reasonable configurable starting point, not an experimentally optimal number for every learner.

Research on L2 vocabulary, comprehension/production grammar instruction, interleaving and phonetic training supports matching practice to the target skill. It does not show that learning terminology alone makes someone fluent, nor that banning terminology itself has been experimentally tested. No fixed card count or universal ratio of cards to immersion. Anki complements real reading, listening, conversation, writing and feedback.

Key research:
- Karpicke & Roediger (2008), retrieval of foreign vocabulary: https://doi.org/10.1126/science.1152408
- Dunlosky et al. (2013), review of learning techniques: https://doi.org/10.1177/1529100612453266
- Cepeda et al. (2006), spacing meta-analysis: https://doi.org/10.1037/0033-2909.132.3.354
- Cepeda et al. (2008), retention horizon: https://doi.org/10.1111/j.1467-9280.2008.02209.x
- Rowland (2014), testing effect: https://pubmed.ncbi.nlm.nih.gov/25150680/
- Pashler et al. (2005), corrective feedback: https://pubmed.ncbi.nlm.nih.gov/15641900/
- Kim & Webb (2022), L2 spacing meta-analysis: https://doi.org/10.1111/lang.12479
- Latimier et al. (2021), spaced retrieval: https://doi.org/10.1007/s10648-020-09572-8
- Carpenter, Pan & Butler (2022), spacing and retrieval: https://doi.org/10.1038/s44159-022-00089-1
- Webb et al. (2020), intentional L2 vocabulary activities: https://eric.ed.gov/?id=EJ1277328
- Spada & Tomita (2010), grammar instruction: https://doi.org/10.1111/j.1467-9922.2010.00562.x
- Shintani, Li & Ellis (2013), comprehension vs production grammar instruction: https://doi.org/10.1111/lang.12001
- Nation (2007), Four Strands (pedagogical framework): https://doi.org/10.2167/illt039.0
- Wozniak, Twenty rules (practice guidance, not controlled trial): https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge
- Anki manual: https://docs.ankiweb.net/

The original Mandarin research document and its detailed spacing/recall chapter are retained in research/MANDARIN_ORIGINAL_RULEBOOK.md for provenance. Its project-specific claims and source-access statements are historical; do not treat them as independently reverified by this migration. See research/PRACTICE_REVIEW.md for newly checked public examples, source limits and conflicts. The universal standard incorporates the original seven-phase process: setup, understand, select, formulate, QA, review, maintain.

## 6. Review and QA
Start with a sustainable load, e.g. 5–10 new cards/day, adjust to actual review time. Stop introducing new material if reviews pile up; do not hide backlog by default. Mark difficult items for batch revision. Compare delayed unaided recall and performance in new utterances, not just Anki scores or immediate familiarity. Support focused initial learning, adequate sleep and sustainable review load; do not prescribe a rigid study ratio.

For repeatedly missed cards, diagnose in this order: (1) was the target understood/taught? (2) is the cue ambiguous or leaking the answer? (3) are prerequisites or audio wrong? (4) are multiple operations being graded? (5) does a competing form interfere? (6) does the cue match the desired skill? Repair or propose a focused contrast before simply increasing repetitions. Keep IDs for equivalent repairs; if a cue now tests a genuinely different operation, do not silently reuse the old scheduling history.
Check every card: one goal; short; no jargon; no spoiler; appropriate support language; target language correct; one example; comprehensible context (strict known words where required); correct audio; companion directions where needed; existing ID/source checked. Automated lint is not a language expert, cannot measure actual reading time, and cannot approve import.
