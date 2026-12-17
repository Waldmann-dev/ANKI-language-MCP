# How Learning Works
## A research-informed handbook for durable knowledge and practical skills

**Edition 1.0 · 17 December 2026**

*From understanding to recall, retention, automaticity and transfer.*

This handbook is for learners, teachers and authors of flashcards, in any subject and any natural language. It consolidates the project's earlier scientific research, the Deep Research synthesis and the practical review of language-learning methods. It is an independent educational guide, not a systematic review or a claim that one method is best for every task.

**Central principle:** Understand what you are learning. Retrieve it without the answer in view. Correct your errors. Return to it over time. Practice using it in the situations where you need it.

For executable flashcard instructions, see the [authoring rules](LANGUAGE_LEARNING_RULES.md), [Agent Skill](.agents/skills/language-anki/SKILL.md) and [worked scenes](EXAMPLE_SCENES.md). For detailed evidence and access limitations, see the [research synthesis](research/HOW_LEARNING_WORKS.md), [original Mandarin research and later spaced-retrieval chapter](research/MANDARIN_EXTENDED_RULEBOOK.md) and [practice benchmark](research/PRACTICE_REVIEW.md).

## Contents

1. [What it means to learn](#1-what-it-means-to-learn)
2. [Attention, understanding and memory](#2-attention-understanding-and-memory)
3. [How knowledge becomes connected](#3-how-knowledge-becomes-connected)
4. [Active recall and feedback](#4-active-recall-and-feedback)
5. [Spaced repetition and forgetting](#5-spaced-repetition-and-forgetting)
6. [Difficulty, interference and transfer](#6-difficulty-interference-and-transfer)
7. [Which study methods work?](#7-which-study-methods-work)
8. [How languages are learned](#8-how-languages-are-learned)
9. [Designing excellent flashcards](#9-designing-excellent-flashcards)
10. [Worked examples across subjects and languages](#10-worked-examples-across-subjects-and-languages)
11. [A practical learning system](#11-a-practical-learning-system)
12. [Diagnosing and repairing learning problems](#12-diagnosing-and-repairing-learning-problems)
13. [Evidence, limitations and references](#13-evidence-limitations-and-references)

## 1. What it means to learn

Learning is a relatively durable change in knowledge or capability attributable to experience. It is not identical to exposure, immediate performance or the feeling of familiarity. A successful answer while a solution is visible says little about whether that answer will be available tomorrow.

Distinguish five outcomes:

| Outcome | What to measure |
|---|---|
| Understanding | Can I make sense of the idea, relationship or example? |
| Recall | Can I produce the answer with appropriate cues and without seeing it? |
| Retention | Can I still retrieve it after a meaningful delay? |
| Automaticity | Can I perform the appropriate operation fluently and with less conscious effort? |
| Transfer | Can I use what I learned in a new, relevant situation? |

A student can understand a grammar explanation yet fail to form a sentence. A person can translate a printed word but fail to recognize it in speech. A programmer can recall a syntax rule but not solve a novel problem. These are differences between learning outcomes, not proof that memorization is worthless.

The instructional cycle:

```mermaid
flowchart TD
    A["Attend and understand"] --> B["Connect to prior knowledge"]
    B --> C["Attempt one meaningful retrieval"]
    C --> D["Check and correct"]
    D --> E["Retrieve again after a delay"]
    E --> F["Practice in varied relevant contexts"]
    F --> G["Test independent real-world use"]
    G --> H{"What is missing?"}
    H -->|Prerequisite or understanding| A
    H -->|Retention or access| C
    H -->|Application| F
```

This is a teaching model, not an anatomical model of the brain or a mandatory sequence for every item. The stages overlap; real learning is iterative.

## 2. Attention, understanding and memory

### Attention and working memory

Attention determines which information receives processing. Working memory supports a limited amount of active information; prior knowledge, chunking and the task affect how much can be handled. A novice may need to consciously coordinate several details that an expert handles as one familiar pattern. Treat estimates of working-memory capacity as conditional findings, not an exact number of items every person can learn. [1–3]

Practical implications:
- Remove irrelevant text, decorations and simultaneous demands.
- Teach prerequisites before expecting independent application.
- Use worked examples when a learner does not yet know how to solve the task.
- Reduce guidance as expertise develops. An explanation useful to a beginner may be redundant for an advanced learner.

Cognitive load is not the same as difficulty. Effort spent retrieving an appropriate target can help learning; effort spent decoding an ambiguous question or unrelated vocabulary is often wasted. A short question may still be hard, and a long answer may be justified in extended practice rather than routine flashcards.

### Encoding and long-term memory

Encoding involves processing an experience into a memory representation. Meaningful connections, attention, prior knowledge and retrieval can support later access. Long-term memory includes knowledge of concepts and facts, experiences and practiced skills; these distinctions are useful but not sealed compartments.

Memory is reconstructive. Retrieval may strengthen access, reveal mistakes or change the way a memory is represented. A wrong answer repeated without correction is not a desirable learning outcome.

### Consolidation and sleep

Memory changes after practice. Sleep is implicated in consolidation of different kinds of memories, although effects depend on the material, task and sleep conditions. [4] A sustainable routine and sufficient sleep support learning better than relying on exhausting last-minute sessions. Do not prescribe a particular sleep stage or claim that sleep automatically turns every exposure into permanent knowledge.

## 3. How knowledge becomes connected

Knowledge is useful when its components can be accessed in relation to one another. Prior knowledge provides a framework for understanding new material; meaningful elaboration can supply additional routes to recall. Incorrect prior beliefs can also interfere with learning. [2,5]

Think of a concept as a network of possible retrieval operations, rather than a single isolated definition.

```mermaid
flowchart LR
    M["Meaning / intention"] --> W["Word or expression"]
    W --> M
    S["Written form"] --> M
    S --> P["Pronunciation"]
    P --> S
    A["Heard speech"] --> M
    A --> P
    G["Grammar pattern"] --> I["Interpretation"]
    M --> G
    G --> U["Use in a new situation"]
```

This is a pedagogical map. It does not claim that knowledge is literally stored in separate anatomical boxes or that all arrows are neurologically independent.

A flashcard can practice one relationship while its feedback reminds the learner of related relationships. Related cards can be linked by a concept ID or topic tag without requiring recall of every attribute on every review. A meaningful chunk such as a familiar expression can count as one target if it is graded as a unit.

**Atomicity is a property of the assessment, not a requirement to strip away all context.** The answer may include concise explanation; a worked example may support transfer without becoming a second question.

## 4. Active recall and feedback

### Retrieval is itself a learning event

Retrieval practice means attempting to bring knowledge to mind before inspecting the correct answer. Low-stakes quizzes, flashcards, self-testing and solving a problem from memory can all implement it. Simply rereading an answer is not the same operation.

Karpicke and Roediger (2008) studied foreign-language word pairs and found a substantial delayed advantage from continued retrieval after initial learning, compared with continued study without retrieval. [6] The specific experiment should not be converted into a guaranteed percentage gain for language fluency.

Yang et al. (2021) synthesized 222 independent classroom studies involving 48,478 students. Their pooled effect of quizzing on achievement was g = 0.499. [8] Rowland (2014) also reported a positive average testing effect compared with restudy. [7] These averages conceal differences in tasks, timing, feedback, controls and learners.

### A good recall attempt

1. Read or hear the cue.
2. Attempt the target without revealing the solution.
3. Commit to an answer, spoken, written or mental as appropriate.
4. Reveal the correct answer and check it against the defined criterion.
5. Correct the error, then let later retrieval test whether the correction persisted.

For spelling, physically writing or typing can be more aligned with the goal than silently recognizing a word. For speaking, say the answer before hearing the model. For hearing, the audio is the cue, not merely decoration on the answer side.

### Corrective feedback

Feedback should identify what was correct, what needs correction and the appropriate form or reasoning. [9,10] It need not be lengthy: one correct answer and one example may suffice. A long explanation belongs in the learning material when the learner does not yet understand.

If recall fails repeatedly, teach the target again, check the cue, or rebuild prerequisites. Do not turn repeated unsuccessful guessing into the study plan. Some deliberate pretesting can be useful under controlled conditions with feedback, but unsupported guessing is not the default for this skill.

## 5. Spaced repetition and forgetting

### Why distribute practice?

Massed practice can produce high immediate performance because the answer is still accessible. Distributed practice creates opportunities to reconstruct knowledge after a delay. A broad synthesis by Cepeda et al. (2006) and later work on retention intervals support spacing for verbal learning. [11,12]

Kim and Webb (2022) analyzed 98 effect sizes from 48 experiments with 3,411 participants in second-language learning. Their synthesis supports a substantial spacing benefit, with results affected by timing and outcome. [13] Latimier et al. (2021) found an advantage for distributing retrieval episodes rather than massing them, without a universal advantage for expanding over uniform spacing. [14]

There is no scientifically mandated day 1–3–7 sequence. Appropriate spacing depends on prior learning, the material, recall success and the time over which the learner needs the knowledge.

### Successive relearning

Successful retrieval across multiple sessions can promote durable memory. [15,16] The practical idea is to understand and retrieve an item successfully, then revisit it in later sessions, instead of pursuing excessive repetitions while it remains fresh.

Forgetting has multiple causes, including interference and cue-dependent access. [17] A lapse does not prove that the knowledge has been entirely erased or that the scheduling algorithm is defective.

### Anki and FSRS

Anki is one implementation of scheduled retrieval, not a theory of learning by itself. FSRS uses review history to model difficulty, stability and retrievability. These are algorithmic estimates rather than direct measurements of neural states. [18]

Grade the target honestly:
- Again: incorrect or not recalled.
- Hard: correct but effortful.
- Good: ordinary successful recall.
- Easy: very easy recall.

A desired retention setting of 90% can be a reasonable starting configuration; it is not a universal optimum. Higher targets can increase review burden. Consult the current Anki documentation and actual review history. Do not change another person's schedule, positions or settings without authorization.

**The card determines what is retrieved. The scheduler determines when. The learning goal determines whether the card should exist.**

## 6. Difficulty, interference and transfer

### Desirable difficulty

A genuine recall attempt can feel less fluent than rereading while promoting better delayed performance. But difficulty is not intrinsically good. Unclear instructions, unknown prerequisites and bad audio are not desirable challenges. Adjust support so the learner can make a meaningful attempt. [1–3,19]

### Interference and interleaving

Similar representations can compete. Establish basic meanings and forms, then practice distinguishing confusing alternatives. Interleaving can be especially helpful where choosing between related categories matters. Brunmair and Richter (2019) found a positive average effect, but results varied by material; word learning did not uniformly favor interleaving. [20]

Do not automatically mix all new vocabulary or turn all sets into large comparison cards. For example, learn the uses of two similar grammatical forms, then ask for the correct one in a single scene.

### Transfer and automaticity

Pan and Rickard (2018) reported a pooled transfer effect of d = 0.40, 95% CI 0.31–0.50, for testing relative to reexposure; results depended on the kind of transfer. [21] Practicing one cue–response relation does not guarantee independent access in a different modality or a distant real-world task.

Three flexible design phases:
- Acquisition: clarify the target, model it and support initial correct performance.
- Automation: retrieve accurately under concise cues and fade unnecessary support.
- Transfer: practice the target in varied, comprehensible situations and test its use independently.

These are not a mandatory three-card sequence. Add a card only when it serves a distinct retrieval need. Use extended problem solving, listening, reading, writing and conversation to assess skills that cannot be reduced to fast reviews.

Automaticity means efficient performance, not merely answering a memorized question quickly. [22]

## 7. Which study methods work?

Dunlosky et al. (2013) evaluated ten common learning techniques. Retrieval practice and distributed practice had high overall utility; other techniques were more conditional. [19] The table below translates research into practical choices, not a ranking valid for every topic.

| Method | When useful | Main limitation |
|---|---|---|
| Retrieval practice | Long-term access to learned knowledge | Needs an appropriate cue and correct feedback |
| Spaced practice | Durable retention across sessions | Timing depends on goals and history |
| Worked examples | Learning unfamiliar procedures and rules | Guidance should decrease with expertise |
| Self-explanation | Understanding why a step or principle works | Long explanations are often poor rapid-review answers |
| Elaborative interrogation | Connecting new ideas to prior knowledge | Learners may generate incorrect explanations |
| Interleaving | Choosing among confusable forms or procedures | Not universally beneficial, especially for new word lists |
| Relevant words and images | Concrete concepts, diagrams, processes | Decorative or redundant media can add load |
| Deliberate practice | Correcting a specific performance weakness | Practice quality matters; time alone cannot explain expertise |
| Rereading | Initial comprehension or checking details | Familiarity can be mistaken for independent recall |
| Highlighting | Selecting material to process | Marking itself does not ensure durable learning |
| Mnemonics | Arbitrary associations, unfamiliar forms | Should support eventual direct access, not become a permanent obstacle |
| Practice in authentic tasks | Transfer, complex performance, fluency | Requires feedback and a suitable level of challenge |

Self-explanation, feedback and multimedia design have research support, but their effects depend on implementation. [10,23,24] The deliberate-practice literature does not justify a universal hours-to-mastery formula. [25] Avoid unsupported learning-style matching: choose the modality required by the task, not a presumed visual or auditory learner type.

## 8. How languages are learned

Language knowledge includes form, sound, spelling, meaning, morphology, syntax, collocation, usage and pragmatic choices. These properties are related, but understanding an item does not necessarily mean producing it fluently. Adult vocabulary research emphasizes meaningful links between forms and meanings, repetition and retrieval. [26]

### Vocabulary and sentence mining

A useful vocabulary item is frequent, relevant to the learner's goals, or needed by the current course or authentic material. Frequency is one consideration, not an automatic selection rule. Prefer a single intended sense. Disambiguate polysemy with a short context rather than treating all translations as independently graded answers.

Use an isolated word when its meaning is clear. Use a short sentence or phrase when context distinguishes the intended sense, collocation or grammar. Sentence mining works best when the surrounding material is understood; one new focal target is a useful authoring heuristic, not a precisely established scientific threshold.

### Grammar: structure and function

Explicit instruction can be useful; learning the name of a rule alone does not teach the learner to use it. L2 grammar research distinguishes comprehension-oriented and production-oriented instruction, and performance can depend on the practiced operation. [27,28]

For a genuinely new construction, this project normally uses two core cards:
1. Position or pattern: where does a form go, or how is the structure assembled?
2. Meaning or use: what does it express, or when would a speaker use it?

A third application card may be worthwhile when it tests a distinct and useful operation. Do not create it automatically.

A short transferable grammatical rule belongs in the **main answer** on a rule card. A concrete instance belongs in a separate **example box** below it. A translation-only answer would remove the intended structural learning target. If the task explicitly asks for a translation or missing form, the answer must instead provide that form. The prompt and assessment criterion decide which layout is appropriate.

### Listening, pronunciation and writing

| Desired skill | Cue → graded response |
|---|---|
| Recognize a written word | Written form → meaning |
| Produce a word | Meaning or situation → target form |
| Decode speech | Audio → phonological form (e.g. Pinyin) |
| Understand speech | Audio → meaning |
| Speak | Written form or intent → spoken production |
| Write | Meaning or sound with disambiguating context → written form |
| Understand a construction | Sentence → one intended interpretation |
| Use a construction | Intent or context → one form or pattern |

For listening, show no transcript or revealing filename before recall. For pronunciation, attempt speaking before playing the reference recording. Matching a model by ear is not automatic pronunciation grading. Use verified audio, practical mouth cues and controlled contrasts. Phonetic-training reviews support perceptual training and stimulus variability in relevant contexts, but not every gain transfers equally to spontaneous speech. [29–31]

For scripts, train the actual reading or writing operation. Stroke-name quizzes are not a substitute for writing a character. A learner may deliberately study terminology for another purpose, but that is not this language-use skill's default.

### Beyond flashcards

Nation's Four Strands framework balances meaning-focused input, meaning-focused output, language-focused learning and fluency development. [32] This is a pedagogical framework rather than an experimentally optimized time allocation for every learner. Read, listen, talk and write in addition to studying cards. Seek correction and assess unfamiliar utterances and real conversations.

## 9. Designing excellent flashcards

Define the learning target before writing the question. A card should be a small, unambiguous test of something worth learning. It is not a miniature textbook page.

| ID | Authoring rule | Evidence classification |
|---|---|---|
| R1 | One independently assessable retrieval operation | B/C |
| R2 | Short prompt and answer, ordinary card within 10 seconds, answer readable in 2–3 seconds | C |
| R3 | Clear cue and grading criterion; no trivia or unnecessary ambiguity | B |
| R4 | Ask for useful language structure, interpretation or use, not merely terminology | B/C |
| R5 | Attempt recall first; reveal accurate feedback afterward | A |
| R6 | One concise meaningful example in familiar context; respect stricter profiles | B/C |
| R7 | Match cue and response to the skill; separate different operations | A/B |
| R8 | Focused contrast of two items; verified, appropriately placed audio | B/C |
| R9 | Space retrieval; diagnose failure early; mandatory review at 20 encounters with 0% success | A/C |
| R10 | Protect existing notes, IDs, positions, decks and review history | O |

A = robust empirical principle; B = supported application, with boundary conditions; C = editorial design heuristic; O = operational protection. Mixed labels distinguish evidence for a principle from its exact implementation. All ten rules are the project's authoring policy. There is no controlled evidence establishing that precisely ten seconds, two items, one example or twenty encounters are optimal universal boundaries.

### What one card means

One card has one cue, one intended retrieval operation and one assessment criterion. It can accept equivalent correct responses. A short explanatory note or example does not become an extra assessed task.

A card about the position of a measure word asks for a pattern. A card about producing a specific phrase asks for the phrase. Both may be worthwhile, but they are not interchangeable. Do not remove the structural rule from a pattern card merely to make it look like a translation card.

Use a separate gray example box for concrete language feedback in this project's card templates. Keep the principal answer readable in a glance. For a minimal pair the two examples may belong together, with exactly one feature being contrasted. For Mandarin use Hanzi + Pinyin + English in the example, and verified audio where required by the profile. Do not invent assets or learned vocabulary.

### Authoring workflow

1. Identify goal, level, language variety, known prerequisites, material and existing cards.
2. Choose a real situation and the exact operation the learner needs.
3. Teach unfamiliar material before testing; write a short and specific cue.
4. Write the answer that matches the cue; add a concise example separately.
5. Check naturalness, accuracy, ambiguity, answer leakage, timing, audio and coverage.
6. Review actual rendered front and back; revise failures without disrupting existing scheduling.
7. Test a new context outside routine reviews.

## 10. Worked examples across subjects and languages

All examples are illustrative drafts. Their course prerequisites and audio must be checked before deck import. The quoted example sections represent the gray feedback boxes used in the actual card template, not additional questions.

### Mandarin: measure words (pattern)

**Front:** When you count books, where does the measure word go?

**Back:** Number + measure word + noun

> **Example:** 三本书 (sān běn shū) — three books.

The assessment is the transferable order, not whether the learner can translate the example. A separate application, if needed, could ask for the missing 本 in 三___书. For this Mandarin deck the prompt should include the relevant Hanzi with Pinyin when they are used, and the example requires verified audio. The pattern is for this ordinary counting construction; it is not a claim that every number expression in Chinese uses it.

### Mandarin: question particle (position and use)

| Target | Front | Main answer | Example (feedback) |
|---|---|---|---|
| Position | Where do you put 吗 (ma) to turn a statement into a yes/no question? | At the end. | 他忙吗？ Tā máng ma? — Is he busy? |
| Use | You want to ask if someone is busy. What do you add? | 吗 (ma) | 你忙吗？ Nǐ máng ma? — Are you busy? |

An unrelated quiz about the name of the particle is not required. A useful separate response card could ask how to say someone is not busy when asked 他忙吗; the answer is 不忙, not a generic 不是.

### Turkish: direction suffix

**Front:** When you say you are going to a place, where does the ending go?

**Back:** After the place noun.

> **Example:** Okula gidiyorum. — I am going to school.

A distinct application card can ask Okul___ gidiyorum. (to school) → -a. Teach the vowel-harmony variant before testing Ev___ gidiyorum. → -e. Do not treat different suffix choices as if they were already mastered.

### German: polite request

**Front:** Complete: Ich hätte gern ___ Kaffee. (a coffee)

**Back:** einen

> **Example:** Ich hätte gern einen Kaffee. — I'd like a coffee.

This is an application card, not a test of the name of the grammatical case. A separate structural card can teach the relevant form with a short pattern.

### English: contrasting meanings

**Front:** I have lived here ___ 2020. (starting point)

**Back:** since

> **Example:** She has worked here since Monday.

Teach *for* with a duration separately. If the two compete, a later focused choice can distinguish them. Do not require the entire grammar explanation on this completion card.

### Japanese: polite functional expression

**Front:** You are at a station and want to ask where the exit is. What do you say? (Use どこですか.)

**Back:** 出口はどこですか。

> **Example:** 駅はどこですか。 — Where is the station?

The cue specifies the construction to avoid ambiguous grading. Accept natural equivalents when the target is general communication rather than a particular construction.

### Beyond languages: biology, mathematics and programming

| Field | Front | Back | Example / feedback |
|---|---|---|---|
| Biology | What process converts light energy into chemical energy in plants? | Photosynthesis | Light energy helps form sugars from carbon dioxide and water. |
| Mathematics | What is the derivative of x²? | 2x | At x = 3, the slope is 6. |
| Programming (Python) | Which built-in returns the number of items in a list? | len() | len([4, 7, 9]) returns 3. |
| History | What year did the Berlin Wall open? | 1989 | The border opening took place on 9 November. |

These cards train limited targets. To learn mathematical reasoning, solve unfamiliar problems. To learn programming, implement and debug actual code. To learn history, explain and compare sources, causes and consequences. Do not confuse flashcard accuracy with domain expertise.

## 11. A practical learning system

A sustainable learning routine combines preparation, retrieval and independent use.

| Activity | Purpose |
|---|---|
| Preview or lesson | Understand new material, identify prerequisites |
| Create/select cards | Choose only useful and independently assessable targets |
| Scheduled reviews | Retrieve with honest grading and corrective feedback |
| Targeted practice | Address a real weakness, not just increase volume |
| Authentic use | Read, listen, write, converse, solve or build |
| Periodic evaluation | Check delayed retention and performance in unfamiliar contexts |

A possible 45-minute language session is 10 minutes of due reviews, 10 minutes of new lesson material, 15 minutes of comprehensible listening/reading and 10 minutes of speaking/writing with feedback. This is an example, not a scientifically optimal ratio. Adjust according to level, time and goals. Stop adding new material when the review workload becomes unsustainable.

### Motivation and metacognition

Choose personally relevant goals and attainable tasks. Track behavior and outcomes instead of relying on the feeling of fluency. Predict whether you can recall something, then test the prediction without the answer visible. Compare today's performance with delayed checks.

Useful measures:
- Accuracy on delayed, unaided recall of the intended target.
- Time and effort per review; review burden over several weeks.
- Recurring confusions and prerequisite failures.
- Understanding of previously unseen material at a suitable level.
- Ability to use learned forms in new contexts.
- Specific correction from a teacher, partner or verified reference.

Do not infer causation from a higher Anki streak, a larger deck or a better self-reported score. These may reflect changing item difficulty, selection, prior ability or practice outside the app.

## 12. Diagnosing and repairing learning problems

When a card repeatedly fails, diagnose its learning design before simply increasing the number of repetitions.

| Symptom | Possible cause | Repair |
|---|---|---|
| I cannot explain the answer even after reveal | Missing understanding or prerequisites | Teach the target with a worked example |
| Multiple answers seem reasonable | Ambiguous cue | Specify sense, situation or accepted equivalents |
| I remember only the first half | Several independent targets | Split, preserving an equivalent existing note ID where possible |
| I recognize it but cannot say it | Wrong retrieval direction | Add focused production if the goal requires it |
| I fail to understand the audio | Phonetic discrimination, speed, vocabulary or wrong recording | Check recording and isolate the relevant operation |
| I confuse two known forms | Interference | Establish each separately, then test a controlled contrast |
| I answer correctly but cannot use it elsewhere | Context-specific access | Vary contexts and practice authentic use |
| I know it only when hints are visible | Answer leakage or dependence on support | Fade revealing cues, retain necessary disambiguation |
| Reviews keep piling up | Excessive workload, backlog or overly broad cards | Reduce new intake; inspect design and scheduler settings |
| I forgot after a long gap | Ordinary lapse or an unsuitable interval | Correct, grade honestly, evaluate history |

For this project, review persistent failures early; at 20 encounters with 0% success card review is mandatory. This is a repair threshold, not a biological law. No actual learner's problem cards can be diagnosed from source TSV files alone.

### Data integrity

Never silently delete, reorder, move, import or reset cards. Confirm the real note IDs, templates, field order, audio and scheduling history before generating a replacement package. Reuse an existing ID when the corrected card tests an equivalent operation. When a genuinely different operation replaces it, do not assume the previous learning history is valid. Provide deletion proposals for approval; a draft or lint pass is not import authorization.

## 13. Evidence, limitations and references

### What the evidence can and cannot tell us

The handbook draws on the repository's existing research and a targeted recheck of selected publication records for retrieval, spacing and transfer. It is a narrative synthesis, not a preregistered systematic search or a fresh full-text assessment of every cited paper. Google Scholar was requested in the earlier research but direct access was unreliable; other indexed sources, journals and public manuscripts were used. The research files preserve access notes. Some papers were available only as abstracts or excerpts.

Experimental effects apply to studied populations, materials, comparators and assessments. Standardized differences such as Hedges' g or Cohen's d are not percentage points and cannot be added together. Classroom findings need not equal laboratory findings; durable recall is not the same as far transfer. The earlier research notes a 2026 classroom synthesis with smaller retrieval and spacing estimates; consult the [research record](research/HOW_LEARNING_WORKS.md) for its cited source and access limitation rather than assuming a universal effect.

A few key estimates:

| Finding | Study | Interpretation |
|---|---|---|
| Classroom quizzing g = 0.499 | Yang et al. (2021) [8] | Average achievement effect across heterogeneous studies |
| L2 spacing: 48 experiments, 3,411 participants | Kim & Webb (2022) [13] | Spacing supports L2 retention, with moderators |
| Transfer d = 0.40 (CI 0.31–0.50) | Pan & Rickard (2018) [21] | Positive average transfer to tested outcomes, not guaranteed fluent use |

Blogs, tutorials, public deck ratings and download counts provide implementation ideas rather than causal evidence. Earlier reviews considered Refold, Fluent Forever and sentence-mining workflows and public descriptions of Japanese, German, English, Mandarin and Turkish decks. AnkiWeb-wide download rankings were not reliably accessible, the sample decks were not independently downloaded and inspected, and the videos were reviewed through accessible descriptions or chapter metadata rather than complete playback. See [the practical benchmark](research/PRACTICE_REVIEW.md) for the precise scope.

### Research references

1. Cowan, N. (2010). Working memory capacity. [Full-text record](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034/).
2. Cognitive load and instructional design. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/20078759/).
3. Cognitive load theory and educational practice. [Review](https://doi.org/10.1177/0963721420922183).
4. Rasch, B., & Born, J. (2013). About sleep's role in memory. [DOI](https://doi.org/10.1152/physrev.00032.2012).
5. van Kesteren, M. T. R., et al. (2012). Schema and novelty in memory encoding. [PubMed](https://pubmed.ncbi.nlm.nih.gov/22398180/).
6. Karpicke, J. D., & Roediger, H. L. (2008). The critical importance of retrieval for learning. [DOI](https://doi.org/10.1126/science.1152408).
7. Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. [DOI](https://doi.org/10.1037/a0037559).
8. Yang, C., et al. (2021). Testing (quizzing) boosts classroom learning: A systematic and meta-analytic review. [PubMed](https://pubmed.ncbi.nlm.nih.gov/33683913/).
9. Pashler, H., et al. (2005). When does feedback facilitate learning of words? [PubMed](https://pubmed.ncbi.nlm.nih.gov/15641900/).
10. Wisniewski, B., Zierer, K., & Hattie, J. (2020). The power of feedback revisited: A meta-analysis. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32038429/).
11. Cepeda, N. J., et al. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. [DOI](https://doi.org/10.1037/0033-2909.132.3.354).
12. Cepeda, N. J., et al. (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. [DOI](https://doi.org/10.1111/j.1467-9280.2008.02209.x).
13. Kim, S. K., & Webb, S. (2022). The effects of spaced practice on second language learning: A meta-analysis. [DOI](https://doi.org/10.1111/lang.12479).
14. Latimier, A., Peyre, H., & Ramus, F. (2021). A meta-analytic review of the benefit of spacing out retrieval practice episodes on retention. [DOI](https://doi.org/10.1007/s10648-020-09572-8).
15. Rawson, K. A., & Dunlosky, J. (2011). Optimizing schedules of retrieval practice for durable and efficient learning. [PubMed](https://pubmed.ncbi.nlm.nih.gov/21707204/).
16. Dunlosky, J., & Rawson, K. A. (2016). Effects of successive relearning on recall. [PubMed](https://pubmed.ncbi.nlm.nih.gov/27027887/).
17. Miller, R. R. (2021). Forgetting and memory access. [PubMed](https://pubmed.ncbi.nlm.nih.gov/33794376/).
18. Anki Manual. [FSRS documentation](https://docs.ankiweb.net/deck-options.html#fsrs). Software documentation, not a peer-reviewed experiment.
19. Dunlosky, J., et al. (2013). Improving students' learning with effective learning techniques. [DOI](https://doi.org/10.1177/1529100612453266).
20. Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators. [DOI](https://doi.org/10.1037/bul0000209).
21. Pan, S. C., & Rickard, T. C. (2018). Transfer of test-enhanced learning: Meta-analytic review and synthesis. [DOI](https://doi.org/10.1037/bul0000151).
22. Suzuki, Y., Maie, R., & Hui, B. (2025). Research timeline: Automatization in second language learning. [Journal record](https://www.cambridge.org/core/journals/language-teaching/article/research-timeline-automatization-in-second-language-learning/30C96770C708A4A9513570F47F40F054).
23. Bisra, K., et al. (2018). Inducing self-explanation: A meta-analysis. [ERIC](https://eric.ed.gov/?id=EJ1186664).
24. Noetel, M., et al. (2022). Multimedia design for learning: An overview of reviews. [DOI](https://doi.org/10.3102/00346543211052329).
25. Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). Deliberate practice and performance: A meta-analysis. [PubMed](https://pubmed.ncbi.nlm.nih.gov/24986855/).
26. Rice, C. A., & Tokowicz, N. (2020). A review of laboratory studies of adult second language vocabulary training. [Journal](https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/review-of-laboratory-studies-of-adult-second-language-vocabulary-training/18F0A5D1FFC829CE05931B2EEE83124A).
27. Shintani, N., Li, S., & Ellis, R. (2013). Comprehension-based versus production-based grammar instruction. [DOI](https://doi.org/10.1111/lang.12001).
28. Spada, N., & Tomita, Y. (2010). Interactions between type of instruction and type of language feature: A meta-analysis. [DOI](https://doi.org/10.1111/j.1467-9922.2010.00562.x).
29. Yao et al. (2025). Phonetic training meta-analysis. [DOI](https://doi.org/10.1044/2024_JSLHR-24-00432).
30. Uchihara, T., Karas, M., & Thomson, R. I. (2025). High-variability phonetic training meta-analysis. [DOI](https://doi.org/10.1017/S0272263125100879).
31. Jia & Hew (2021). Listening decoding research synthesis. [DOI](https://doi.org/10.1016/j.edurev.2021.100392).
32. Nation, I. S. P. (2007). The four strands. [DOI](https://doi.org/10.2167/illt039.0).
33. Carpenter, S. K., Pan, S. C., & Butler, A. C. (2022). The science of effective learning with spacing and retrieval practice. [DOI](https://doi.org/10.1038/s44159-022-00089-1).
34. Wozniak, P. (1999). Twenty rules of formulating knowledge. [Practice guide](https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge); not a controlled trial.
35. Nakata, T. (2017). Does repeated practice make perfect? The effects of within-session repeated retrieval on second language vocabulary learning. [DOI](https://doi.org/10.1017/S0272263116000280).
36. Bahrick, H. P., et al. (1993). Maintenance of foreign language vocabulary and the spacing effect. [DOI](https://doi.org/10.1111/j.1467-9280.1993.tb00571.x).

---

**Final principle:** Learn to understand, remember and actually use knowledge. Keep cards small enough to grade clearly, but connected enough to make what you remember meaningful. Repeat over time, correct mistakes, and use your knowledge beyond the flashcards.
