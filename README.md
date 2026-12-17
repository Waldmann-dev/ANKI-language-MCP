# Language Flashcards

> Optional reading: [How Learning Works](HOW_LEARNING_WORKS.md) — a separate research handbook, not part of the operational skill instructions.

A research-informed, language-independent Agent Skill and Model Context Protocol (MCP) server for creating, auditing and repairing language flashcard drafts. Output can be plain flashcards (text, table or CSV) or an Anki-ready draft — Anki is one optional output/import format, not a requirement. Supports **any natural language**, including languages with no special profile. German, English, Turkish, Mandarin, French, Spanish, Japanese and Arabic are worked examples, not a closed list.

> Formerly presented as “ANKI Language MCP”. The repository slug, Render service name/URL and legacy tool/resource names stay unchanged so existing links and clients keep working.

## Card rules at a glance

These ten rules summarize the authoring standard applied by the Agent Skill when creating or reviewing cards. They work for **any natural language**. The complete [Markdown rulebook](LANGUAGE_LEARNING_RULES.md) explains the details, learning science and exceptions.

| Rule | What the skill applies | How it is checked |
|---|---|---|
| **R1 · One target** | One independently assessable fact or language skill per card. | Semantic review |
| **R2 · Keep it short** | Answer: 2–3 seconds. Entire card: max. 10 seconds. Usually 1–2 lines; max. 4. | Line/length lint + timing review |
| **R3 · Clear prompts** | One intended answer; no trivia, tricks, yes/no or unnecessary jargon. | Limited prompt lint + review |
| **R4 · Use the language** | Ask what to say, understand or where to place a form — never just the name of a grammar rule. | Terminology/coverage lint + review |
| **R5 · Active recall** | Recall before reveal; correct feedback afterward. No answer leakage. | Semantic review |
| **R6 · Useful context** | One short, natural example using known words; choose realistic situations. | Example/prerequisite lint + review |
| **R7 · Separate skills** | Train recognition and production as needed; grammar pattern and usage separately; hearing and speaking separately. | Coverage suggestions + review |
| **R8 · Focused contrasts and audio** | Exactly two items per comparison; one difference. Verified audio, labeled controls; listening before recall, speaking reference afterward. | Pair/audio metadata lint + review |
| **R9 · Spaced repetition and repair** | Let your flashcard app (e.g. Anki) schedule reviews; Again for forgotten answers. Review cards after 20 encounters at 0% success. | Scheduler + review history |
| **R10 · Protect the deck** | Preserve note IDs where possible; no unauthorized imports, deletes, moves or scheduling changes. | ID/import review |

**Example — grammar in a real situation**

| Avoid | Prefer |
|---|---|
| What is the grammatical case of *einen*? | Ich hätte gern ___ Kaffee. (a coffee) → **einen** |
| Explain every use of a Turkish suffix. | Okul___ gidiyorum. (to school) → **-a** |

The skill uses short examples and feedback without turning them into additional graded tasks. On grammar rule cards, the main answer is the transferable rule; the gray example box contains the concrete language example. See [example scenes in eight languages](EXAMPLE_SCENES.md).

**Evidence and scope:** Active recall and spaced repetition are research-supported learning principles: understand first, recall without the answer, correct errors, and repeat retrieval over time. Practice the language skill you actually need. The time limits, one-target policy and no-terminology rule are project design choices. The MCP validator detects selected formal issues; the AI or a reviewer must still check meaning, accuracy, naturalness, timing and audio. No formal check alone approves a card for use or import.

**Practical foundations:** [SuperMemo](https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge), [Refold](https://refold.la/roadmap/library/learning-words-with-anki), [Fluent Forever](https://blog.fluent-forever.com/gallery/) and [public language-deck examples](research/PRACTICE_REVIEW.md). The original Mandarin rulebook uses the version before the additional spaced-retrieval research chapter.

## Further reading and skill files
- [Full Markdown rules and research](LANGUAGE_LEARNING_RULES.md) — complete authoring standard and bibliography
- [Eight example scenes and good/bad card patterns](EXAMPLE_SCENES.md)
- [Blogs, videos and public shared-deck benchmark](research/PRACTICE_REVIEW.md)
- [Agent Skill](.agents/skills/language-anki/SKILL.md)
- [Original Mandarin research and course rules](research/MANDARIN_ORIGINAL_RULEBOOK.md) (historical, optional)
- [Optional legacy Mandarin profile](profiles/mandarin-original-skill.md)

The connected AI authors cards. The server provides instructions, context and formal linting, not an LLM, audio generator, importer or language expert. No automatic card changes and no automatic import into Anki or any other app.

## Local installation
Python 3.10+ and a checkout of this repository:
```sh
git clone https://github.com/Waldmann-dev/ANKI-language-MCP.git
cd ANKI-language-MCP
python -m venv .venv
# macOS/Linux:
. .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r mcp/requirements.txt
python mcp/language_anki_server.py
```

A stdio process waits for its MCP client, which normally launches it. Example client configuration (replace absolute paths; Windows uses .venv/Scripts/python.exe and escaped separators):
```json
{
  "mcpServers": {
    "language-flashcards": {
      "command": "/absolute/path/ANKI-language-MCP/.venv/bin/python",
      "args": ["/absolute/path/ANKI-language-MCP/mcp/language_anki_server.py"]
    }
  }
}
```
For a local Streamable HTTP client:
```sh
python mcp/language_anki_server.py --http
```
URL: http://127.0.0.1:8000/mcp (health check: http://127.0.0.1:8000/healthz). By default the HTTP server binds to loopback only. The health check includes a SHA-256 fingerprint of the active skill/rules files and the Render Git commit when available, so deployments can be checked without changing the MCP interface.

## Public hosting on Render
`render.yaml` in the repository root deploys this server as a free Render web service (Frankfurt): connect the repository at dashboard.render.com (New → Web Service, or Blueprint) and Render picks up build/start commands and the `/healthz` health check automatically. The public MCP endpoint is then `https://<service-name>.onrender.com/mcp` — add that URL as a custom MCP server in a compatible client (e.g. ChatGPT, Claude, Cursor).

The server reads `PORT` and `HOST` from the environment (Render sets `PORT`; `render.yaml` sets `HOST=0.0.0.0`), serves stateless Streamable HTTP at `/mcp`, validates Host/Origin headers (the Render hostname is allowed automatically via `RENDER_EXTERNAL_HOSTNAME`; add custom domains through the comma-separated `ALLOWED_HOSTS`/`ALLOWED_ORIGINS` environment variables), limits request bodies to 1 MiB (`MAX_REQUEST_BODY_BYTES`) and rate-limits `/mcp` per client IP (`RATE_LIMIT_PER_MINUTE`, default 120). The endpoint is read-only and unauthenticated: it serves only the public skill/rules text and the card linter, stores nothing, and needs no API keys. Free instances sleep after inactivity, so the first request can take a while.

## MCP interface
| Name | Function |
|---|---|
| get_flashcard_skill (alias: get_anki_skill) | Operational authoring instructions |
| get_flashcard_rules (alias: get_anki_rules) | Universal rules and research |
| get_example_scenes | Worked scene-to-card patterns |
| get_practice_research | Practice benchmark and limitations |
| get_language_profile | Optional general or legacy Mandarin profile |
| prepare_flashcard_task (alias: prepare_anki_card_task) | Source, target/support language, level, variety, script, scene, known vocabulary, existing cards, task and goals |
| validate_flashcards (alias: validate_anki_cards) | Formal draft lint, coverage suggestions and manual checks |
| create_flashcards (alias: create_anki_cards) | MCP prompt for host AI |
Resources: language-flashcards://skill, /rules, /scenes, /research (legacy language-anki:// URIs keep working).

Example request: "Use Language Flashcards to make short A1 Turkish flashcards from this dialogue as a table. My support language is German. Prioritize useful grammar and speaking. Use these known words [list], retrieve example scenes, validate drafts, and do not import."

No profile required for any language. Optional legacy Mandarin preserves course-specific constraints, including Pinyin, audio voices and pause. The linter checks common structures and a limited set of English/German question patterns. It cannot certify meaning, naturalness, timings, actual audio or import readiness. All drafts require semantic review.

## Tests
```sh
python -m unittest discover -s mcp -p "test_*.py" -v
```
GitHub Actions runs the unit tests on push/PR when enabled. Use MCP Inspector or your MCP host for an end-to-end protocol check. See SDK docs https://py.sdk.modelcontextprotocol.io/v1/ and Agent Skills format https://agentskills.io/specification. Pull updates to refresh the rulebook. No network calls, credentials or flashcard-app access required by the server.

## ChatGPT plugin — publisher and policies

**Language Flashcards** is maintained by **waldm_dev** as a free, independent educational skills-only plugin. The standalone MCP server is a separate optional integration and is not connected to the public plugin package.

- [Privacy notice](PRIVACY.md)
- [Terms of use](TERMS.md)
- [Support and contact](SUPPORT.md)
