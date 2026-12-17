# Language Flashcards: universal authoring standard for language learning
Version 2.0 — 2026-12-17

Any natural language, with or without a dedicated profile. Set target language, explanation language, variety, level, script, course and learned prerequisites for each task. Do not silently default to Mandarin or English. Language-specific constraints override defaults only when supplied or explicitly selected.

## 1. Mandatory design gates
- Exactly one independently assessable retrieval target per card. A meaningful lexical chunk can be one unit. Split unrelated facts or requests.
- Answer readable in 2–3 seconds; reading and recall at most 10 seconds for ordinary cards. Usually 1–2 lines; no more than 4. These are editorial rules, not experimentally established universal thresholds. Longer free speaking/writing belongs outside this deck.
- Clear concrete prompt, one intended answer (accept explicitly equivalent variants). No trivia, trick questions, yes/no questions, or recall of grammar jargon, names of rules, linguistic classifications or category counts. Technical terms may be metadata, not language-learning targets.
- Ask what to say, understand, hear, distinguish, spell or place in a sentence. Teach a structure before testing it. Don't test knowledge the learner has not encountered.
- Active recall before reveal, with correct feedback afterward. Avoid hints revealing the tested answer; the target form is legitimate input for comprehension, not production.
- One natural short example per card unless the two examples are themselves the contrast; examples are not extra assessed tasks. Separate examples from the short answer, translate when useful, use learned vocabulary. Two example sentences on separate lines; word pairs may use a dot separator.
- Compare exactly two items, one feature. Minimal pairs differ in only one relevant sound dimension; feedback gives only the distinguishing feature or identification appropriate to the task. Use verified audio, no unsupported equivalences.
- Pronunciation: clear everyday mouth/air/voice cue, familiar-language comparison only when accurate, target-language audio; no IPA/jargon by default. Separate hearing from speaking. A listening stimulus plays before recall; speaking reference after the attempt. Label playback, hide revealing filenames; one speaker per card by default. Voice allowlists and pauses are deck-specific.
- Preserve existing IDs for equivalent edits, reuse one ID when splitting where possible. No silent deletes, moves, scheduling changes or imports. Inspect the actual target schema before generating TSV/APKG. Record deletion proposals for approval.
- At 20 encounters with 0% success, mandatory review: check comprehension, ambiguity, prerequisites, overload, interference, incorrect audio or difficulty. This is a practical threshold, not proof the card alone caused failure.

## 2. How language knowledge is distributed
A pedagogical network, not an anatomical map. Language ability depends on relationships among sound, script, meaning, morphology, syntax, phraseology, pragmatics and fluent processing.

| Target relationship | Retrieval task |
|---|---|
| Written form → meaning | Reading / vocabulary recognition |
| Meaning or situation → form | Vocabulary and phrase production |
| Audio → meaning or form | Listening / sound discrimination |
| Notation or word → speech | Pronunciation |
| Sound or meaning → spelling | Writing where useful |
| Situation → grammatical position/pattern | Structure |
| Intent → appropriate construction | Grammar usage / pragmatics |
| Sentence → interpretation | Understanding grammar in context |
| Partial utterance → one missing form | Constrained grammar or collocation |
| Familiar context → natural response | Short functional phrase |

Course → unit → scene → concept → retrieval target. Link concepts with tags/metadata rather than testing their labels. One note may generate several cards, but each card tests one direction. Do not mistake knowledge of a translation for spontaneous conversational ability.

## 3. Card selection
Vocabulary: train receptive and productive directions when both are learning goals. Prefer one meaning per card. For beginners in a comprehensive deck, plan both directions and relevant hearing/speaking; for input-focused mining, recognition first can be efficient, then add production for important active items. Do not force four cards for every word already mastered or irrelevant to the goal. Pronunciation is a distinct skill. Writing/character recall is optional according to goals. Check existing cards for companions.

Grammar: two core cards per genuinely new construction: (1) position/pattern or form, (2) meaning/use or interpretation. On a pattern or usage card, put the short transferable rule or function in the main answer and the concrete translated example in the separate gray example box. If the question asks for a particular form instead, answer that form. Optional third card is a constrained completion, transformation or repair targeting one operation; do not generate full grammar tables as answers. Morphology (case, agreement, tense, suffix) gets a small inflection-in-context task, not a terminology quiz. Separate exceptions only when necessary.

Sentence mining: select a short authentic line from a text/dialogue the learner understood. One new target (roughly i+1, an authoring heuristic, not a measured law); familiar context, one sense; trim extraneous text without changing meaning. Include source/timestamp only in metadata. If a sentence contains several new targets, teach prerequisites or extract separate cards. No blanket translation of complex sentences or every word in a source.

Use image→word for unambiguous concrete nouns/actions when relevant; avoid decorative pictures, culturally ambiguous images and answer-revealing text. Use target-language definitions at an appropriate level, bilingual glosses when clearer. A short L1 gloss is not a failure of immersion.

## 4. Scene-first workflow
1. Establish target language, support language, learner level, dialect, goal, source and learned vocabulary. If unknown, mark drafts and assumptions; no claim of import-readiness.
2. Select a realistic situation (ordering, commuting, messaging, meeting, asking for help, appointments, work, stories) and identify the communicative intent.
3. Identify the useful new word, construction or sound; map it to individual retrieval targets. Prioritize frequency, course relevance and personal need. Frequency alone is not enough.
4. Choose cue modality and direction. Keep the scene short; a scenario is not an excuse for a long question.
5. Produce draft front/back, one feedback example, accepted equivalents, source, any audio plan and prerequisite checks.
6. Run formal lint and semantic review: correctness, naturalness, regional variety, exact retrieval target, ambiguity, timing, answer leakage, known words, audio identity/order and companion coverage.
7. Repair violations; report blockers, do not claim readiness until verified. User approves actual edits/import. Maintain IDs and positions.

See EXAMPLE_SCENES.md for concrete patterns in several languages and a recipe for unlisted languages.

## 5. Practical foundations

The authoring workflow follows the original project rules and practical guidance from established language-learning resources:

- [SuperMemo: Twenty rules of formulating knowledge](https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge) — minimum information, unambiguous cues, avoiding overloaded cards.
- [Refold: Learning words with Anki](https://refold.la/roadmap/library/learning-words-with-anki) and [Sentence Mining](https://refold.la/roadmap/library/sentence-mining) — useful vocabulary, familiar context and authentic examples.
- [Fluent Forever: card gallery](https://blog.fluent-forever.com/gallery/) and [ear training](https://blog.fluent-forever.com/ear-training-flashcards/) — separate sound discrimination, pronunciation, form and meaning.
- [Anki manual](https://docs.ankiweb.net/) — review scheduling and honest grading.

See [the practice benchmark](research/PRACTICE_REVIEW.md) for examples of public language decks and the limitations of that review. The [original Mandarin rulebook](research/MANDARIN_ORIGINAL_RULEBOOK.md) is the December 16 version before the later dedicated spaced-retrieval chapter. These are practical authoring guides, not evidence that every exact card rule is optimal. Let the flashcard app schedule reviews; recall before revealing the answer, and mark forgotten answers Again. Do not prescribe fixed intervals or a retention setting. Extended research is optional reading, not an additional authoring requirement.

**Three findings worth applying:**
- [Active recall (Karpicke & Roediger, 2008)](https://doi.org/10.1126/science.1152408): understand first, then retrieve without seeing the answer; correct errors immediately after the attempt. Recognizing a revealed answer is not successful recall.
- [Spaced retrieval (Carpenter, Pan & Butler, 2022)](https://doi.org/10.1038/s44159-022-00089-1), supported by [Latimier et al. (2021)](https://doi.org/10.1007/s10648-020-09572-8): repeat successful retrieval across separate sessions rather than repeatedly rereading. Let the scheduler choose the intervals; the card author chooses the learning target.
- [Transfer (Pan & Rickard, 2018)](https://doi.org/10.1037/bul0000151): practice the response you actually need. Hearing, speaking and understanding are distinct tasks; use a familiar example to connect them, and practice the language outside the cards.

These findings reinforce the existing rules, not a new workflow. Keep the challenge in recalling the language, not in interpreting a complicated question. If a card repeatedly fails, check whether it was understood and whether its cue and answer are clear before adding repetitions.

## 6. Review and QA
Start with a sustainable load, e.g. 5–10 new cards/day, adjust to actual review time. Stop introducing new material if reviews pile up; do not hide backlog by default. Mark difficult items for batch revision. Compare performance in new utterances, not just Anki scores.
Check every card: one goal; short; no jargon; no spoiler; appropriate support language; target language correct; one example; known words; correct audio; companion directions where needed; existing ID/source checked. Automated lint is not a language expert, cannot measure actual reading time, and cannot approve import.
