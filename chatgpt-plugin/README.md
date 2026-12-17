# Anki Language Learning — personal ChatGPT plugin

The portable skill-only plugin uses the same canonical rulebook as the MCP server, but requires no MCP endpoint, API key, external account connection or paid hosting. It does not expose the Python lint tool; the skill applies a manual quality review.

## Build or download
From the repository root, run `python scripts/build_chatgpt_plugin.py` (Python 3.10+, standard library only). Output: `dist/anki-language-learning.zip`. GitHub Actions also builds the ZIP: https://github.com/Waldmann-dev/ANKI-language-MCP/actions/workflows/chatgpt-plugin.yml . Open the latest successful run, download the artifact and extract the inner plugin ZIP. Sign in to GitHub if required.

## Use in ChatGPT
On ChatGPT web, open Plugins and connect Plugin Creator if offered. Start a chat with @plugin-creator and ask it to create a personal, skill-only plugin named Anki Language Learning from this repository's canonical skill and references. Or upload the inner plugin ZIP if your account has the plugin-upload option. Availability and installation depend on your account and product surface; a repository commit is not an installed ChatGPT plugin. Public directory submission is not included.

Suggested prompt:
"@plugin-creator Create a personal plugin named Anki Language Learning from https://github.com/Waldmann-dev/ANKI-language-MCP. Use .agents/skills/language-anki/SKILL.md, LANGUAGE_LEARNING_RULES.md, EXAMPLE_SCENES.md, research/PRACTICE_REVIEW.md and the optional Mandarin profile and rulebook. Package references locally, without an MCP server. Keep one independently assessed target, practical grammar, short answers, active recall and manual QA. Support any language and let me install the plugin."

Then test in a new conversation: "@Anki Language Learning Create five A1 Turkish Anki cards from this dialogue. My support language is German. Check each card against the rules; don't import."

Official docs: https://help.openai.com/en/articles/20001256-plugins-in-chatgpt and https://developers.openai.com/plugins/build/plugins .
