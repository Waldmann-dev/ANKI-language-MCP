# ANKI Language MCP

A research-informed, language-independent Agent Skill and Model Context Protocol server for creating, auditing and repairing Anki card drafts. Supports **any natural language**, including languages with no special profile. German, English, Turkish, Mandarin, French, Spanish, Japanese and Arabic are worked examples, not a closed list.

## Start here
- [Universal rules and research](LANGUAGE_LEARNING_RULES.md)
- [Eight example scenes and good/bad card patterns](EXAMPLE_SCENES.md)
- [Blogs, videos and public shared-deck benchmark](research/PRACTICE_REVIEW.md)
- [Agent Skill](.agents/skills/language-anki/SKILL.md)
- [Original Mandarin research and course rules](research/MANDARIN_ORIGINAL_RULEBOOK.md) (historical, optional)
- [Optional legacy Mandarin profile](profiles/mandarin-original-skill.md)

The connected AI authors cards. The server provides instructions, context and formal linting, not an LLM, audio generator, Anki importer or language expert. No automatic card changes.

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
    "language-anki": {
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
URL: http://127.0.0.1:8000/mcp . Loopback only, not a public authenticated endpoint. Cloud clients requiring remote HTTPS MCP need a separately deployed and secured service. No deployment included. An AI with GitHub access can also read the skill and Markdown directly.

## MCP interface
| Name | Function |
|---|---|
| get_anki_skill | Operational authoring instructions |
| get_anki_rules | Universal rules and research |
| get_example_scenes | Worked scene-to-card patterns |
| get_practice_research | Practice benchmark and limitations |
| get_language_profile | Optional general or legacy Mandarin profile |
| prepare_anki_card_task | Source, target/support language, level, variety, script, scene, known vocabulary, existing cards, task and goals |
| validate_anki_cards | Formal draft lint, coverage suggestions and manual checks |
| create_anki_cards | MCP prompt for host AI |
Resources: language-anki://skill, /rules, /scenes, /research.

Example request: "Use language-anki to make short A1 Turkish cards from this dialogue. My support language is German. Prioritize useful grammar and speaking. Use these known words [list], retrieve example scenes, validate drafts, and do not import."

No profile required for any language. Optional legacy Mandarin preserves course-specific constraints, including Pinyin, audio voices and pause. The linter checks common structures and a limited set of English/German question patterns. It cannot certify meaning, naturalness, timings, actual audio or import readiness. All drafts require semantic review.

## Tests
```sh
python -m unittest discover -s mcp -p "test_*.py" -v
```
GitHub Actions runs the unit tests on push/PR when enabled. Use MCP Inspector or your MCP host for an end-to-end protocol check. See SDK docs https://py.sdk.modelcontextprotocol.io/v1/ and Agent Skills format https://agentskills.io/specification. Pull updates to refresh the rulebook. No network calls, credentials or Anki access required by the server.
