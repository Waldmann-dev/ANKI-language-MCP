"""Build the portable, skill-only ChatGPT plugin from canonical repository docs."""
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
SKILL = "skills/language-anki/"
REFERENCES = {
    "LANGUAGE_LEARNING_RULES.md": "LANGUAGE_LEARNING_RULES.md",
    "EXAMPLE_SCENES.md": "EXAMPLE_SCENES.md",
    "PRACTICE_REVIEW.md": "research/PRACTICE_REVIEW.md",
    "MANDARIN_ORIGINAL_RULEBOOK.md": "research/MANDARIN_ORIGINAL_RULEBOOK.md",
    "mandarin-original-skill.md": "profiles/mandarin-original-skill.md",
}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def build():
    manifest = json.loads(read("chatgpt-plugin/plugin.json"))
    assert manifest["name"] == "anki-language-learning"
    skill = read(".agents/skills/language-anki/SKILL.md")
    replacements = {
        "../../../LANGUAGE_LEARNING_RULES.md": "references/LANGUAGE_LEARNING_RULES.md",
        "../../../EXAMPLE_SCENES.md": "references/EXAMPLE_SCENES.md",
        "../../../research/PRACTICE_REVIEW.md": "references/PRACTICE_REVIEW.md",
        "profiles/mandarin-original-skill.md": "references/mandarin-original-skill.md",
    }
    for old, new in replacements.items():
        skill = skill.replace(old, new)
    # This package has no MCP connection. Use bundled references and a manual
    # checklist, without pretending to have access to the server's lint tool.
    skill = skill.replace(
        "Through MCP call get_flashcard_rules and get_example_scenes.",
        "Read the bundled references directly; no MCP server is connected."
    )
    skill = skill.replace(
        "Run validate_flashcards for lint.",
        "Apply the formal and semantic quality checklist manually."
    )
    skill += """
## ChatGPT plugin execution
This is the skill-only distribution, not the MCP server. All required references
are packaged locally. Do not call get_flashcard_rules, get_example_scenes or
validate_flashcards unless a separate MCP connection is explicitly available.
Use a manual review instead; never claim an automated lint pass. Do not require
GitHub access, a particular language profile, or an external API.
Use the user's requested target/support language and output format. For a
default flashcard draft, return Front, Back, Example and optional source/notes
as text or table; offer CSV or a UTF-8 TSV (e.g. for Anki) for manual import when requested and inspect the target
format if supplied. Never imply that a file was imported or audio generated
unless those actions actually occurred. Preserve the existing review data.
For the optional legacy Mandarin deck, read both Mandarin references.
"""
    assert re.search(r"(?m)^name: language-anki$", skill)
    entries = {"plugin.json": json.dumps(manifest, ensure_ascii=False, indent=2)+"\n",
               SKILL+"SKILL.md": skill}
    for dest, source in REFERENCES.items():
        body = read(source)
        if dest == "mandarin-original-skill.md":
            body = body.replace("../research/MANDARIN_ORIGINAL_RULEBOOK.md",
                                "MANDARIN_ORIGINAL_RULEBOOK.md")
        if dest == "LANGUAGE_LEARNING_RULES.md":
            body = body.replace("research/MANDARIN_ORIGINAL_RULEBOOK.md", "MANDARIN_ORIGINAL_RULEBOOK.md")
            body = body.replace("research/PRACTICE_REVIEW.md", "PRACTICE_REVIEW.md")
        entries[SKILL+"references/"+dest] = body
    OUT.mkdir(exist_ok=True)
    path = OUT / "language-flashcards.zip"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, body in entries.items():
            z.writestr(name, body.encode("utf-8"))
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(entries)
        assert not any(n.startswith("/") or ".." in Path(n).parts for n in z.namelist())
        assert "mcp.json" not in z.namelist()
        assert json.loads(z.read("plugin.json"))["name"] == manifest["name"]
        for n in z.namelist():
            z.read(n).decode("utf-8")
    # Legacy filename kept so the existing GitHub Actions workflow
    # (which this token cannot update) keeps finding its artifact.
    legacy = OUT / "anki-language-learning.zip"
    legacy.write_bytes(path.read_bytes())
    print(f"Built {path} ({path.stat().st_size} bytes)")
    return path


if __name__ == "__main__":
    build()
