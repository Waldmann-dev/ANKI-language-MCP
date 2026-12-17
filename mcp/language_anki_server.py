"""Language Flashcards — read-only, language-agnostic flashcard authoring MCP server.

Cards can be plain text, table, CSV/TSV or Anki-ready drafts; Anki is one
optional output/import format. Legacy tool/resource names (get_anki_*,
language-anki://) remain as aliases for existing clients.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "language-anki" / "SKILL.md"
RULES = ROOT / "LANGUAGE_LEARNING_RULES.md"
SCENES = ROOT / "EXAMPLE_SCENES.md"
RESEARCH = ROOT / "research" / "PRACTICE_REVIEW.md"
MANDARIN = ROOT / "profiles" / "mandarin-original-skill.md"
MANDARIN_RULES = ROOT / "research" / "MANDARIN_ORIGINAL_RULEBOOK.md"
ACTIVE_RULE_FILES = (SKILL, RULES, SCENES, RESEARCH, MANDARIN, MANDARIN_RULES)


def ruleset_revision() -> str:
    """Identify the actual deployed authoring files, not a manually set version."""
    digest = hashlib.sha256()
    for path in ACTIVE_RULE_FILES:
        digest.update(path.relative_to(ROOT).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()

def _csv_env(name: str) -> list[str]:
    return [v.strip() for v in os.environ.get(name, "").split(",") if v.strip()]


# Cloud (Render) sets PORT and RENDER_EXTERNAL_HOSTNAME; locally we stay on
# loopback unless HOST is explicitly set (render.yaml sets HOST=0.0.0.0).
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8000"))
MAX_BODY_BYTES = int(os.environ.get("MAX_REQUEST_BODY_BYTES", str(1024 * 1024)))
RATE_LIMIT_PER_MINUTE = int(os.environ.get("RATE_LIMIT_PER_MINUTE", "120"))

_allowed_hosts = ["127.0.0.1:*", "localhost:*", *_csv_env("ALLOWED_HOSTS")]
_render_host = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "").strip()
if _render_host:
    _allowed_hosts += [_render_host, f"{_render_host}:*"]
_allowed_origins = [
    "http://127.0.0.1:*", "http://localhost:*", *_csv_env("ALLOWED_ORIGINS"),
]
if _render_host:
    _allowed_origins.append(f"https://{_render_host}")

mcp = FastMCP(
    "Language Flashcards",
    host=HOST,
    port=PORT,
    streamable_http_path="/mcp",
    stateless_http=True,
    json_response=True,
    max_request_body_size=MAX_BODY_BYTES,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=_allowed_hosts,
        allowed_origins=_allowed_origins,
    ),
)


@mcp.custom_route("/healthz", methods=["GET"])
async def healthz(request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok", "service": "language-anki",
                        "name": "Language Flashcards",
                        "ruleset_revision": ruleset_revision(),
                        "git_commit": os.environ.get("RENDER_GIT_COMMIT", "")})


class RateLimitMiddleware:
    """Small in-memory per-IP limit for the public /mcp endpoint."""

    def __init__(self, app: Any, limit_per_minute: int) -> None:
        self.app = app
        self.limit = max(1, limit_per_minute)
        self.hits: dict[str, deque[float]] = defaultdict(deque)

    async def __call__(self, scope: dict, receive: Any, send: Any) -> None:
        if scope.get("type") != "http" or scope.get("path") != "/mcp":
            await self.app(scope, receive, send)
            return
        headers = {k.decode("latin-1").lower(): v.decode("latin-1")
                   for k, v in scope.get("headers", [])}
        forwarded = headers.get("x-forwarded-for", "").split(",")[0].strip()
        client = forwarded or (scope.get("client") or ("unknown",))[0]
        now = time.monotonic()
        bucket = self.hits[client]
        while bucket and bucket[0] <= now - 60:
            bucket.popleft()
        if len(bucket) >= self.limit:
            await Response("Rate limit exceeded", status_code=429,
                           headers={"Retry-After": "60"})(scope, receive, send)
            return
        bucket.append(now)
        await self.app(scope, receive, send)

CARD_TYPES = {
    "vocabulary_recognition", "vocabulary_production", "listening",
    "pronunciation", "grammar_pattern", "grammar_usage", "grammar_application",
    "spelling", "collocation", "phrase", "sentence_comprehension", "minimal_pair", "contrast",
}
YES_NO = {
    "en": {"is", "are", "do", "does", "did", "can", "could", "was", "were", "has", "have"},
    "de": {"ist", "sind", "hat", "haben", "kann", "können", "wird", "werden", "war", "waren"},
}
TERM_CUES = (
    "technical term", "linguistic term", "grammatical category",
    "what is this called", "what is the name of the rule",
    "what is the name of this rule", "grammatical term",
    "welcher fachbegriff", "wie heißt der fachbegriff", "wie nennt man diese regel",
    "wie heißt diese regel", "grammatische kategorie",
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@mcp.resource("language-anki://skill")
def skill_resource() -> str:
    return _read(SKILL)


@mcp.resource("language-anki://rules")
def rules_resource() -> str:
    return _read(RULES)


@mcp.resource("language-anki://scenes")
def scenes_resource() -> str:
    return _read(SCENES)


@mcp.resource("language-anki://research")
def research_resource() -> str:
    return _read(RESEARCH)


# New canonical resource URIs; the language-anki:// URIs above stay as aliases.
@mcp.resource("language-flashcards://skill")
def skill_resource_flashcards() -> str:
    return _read(SKILL)


@mcp.resource("language-flashcards://rules")
def rules_resource_flashcards() -> str:
    return _read(RULES)


@mcp.resource("language-flashcards://scenes")
def scenes_resource_flashcards() -> str:
    return _read(SCENES)


@mcp.resource("language-flashcards://research")
def research_resource_flashcards() -> str:
    return _read(RESEARCH)


@mcp.tool()
def get_anki_skill() -> str:
    """Get Language Flashcards instructions for authoring flashcards in any natural language."""
    return _read(SKILL)


@mcp.tool()
def get_anki_rules() -> str:
    """Get practical card design rules with a concise research foundation."""
    return _read(RULES)


@mcp.tool()
def get_example_scenes() -> str:
    """Get example cards from multiple languages and a recipe for any other language."""
    return _read(SCENES)


@mcp.tool()
def get_practice_research() -> str:
    """Get the practical review of blogs, video metadata, shared decks and limitations."""
    return _read(RESEARCH)


@mcp.tool()
def get_language_profile(profile: str = "general") -> str:
    """Optional legacy profile: general or mandarin-original. No profile is required for any language."""
    if profile == "general":
        return _read(RULES)
    if profile == "mandarin-original":
        return _read(MANDARIN) + "\n\n" + _read(MANDARIN_RULES)
    raise ValueError("Unknown optional profile; use general for any language.")


def _context(source_material: str, target_language: str, support_language: str,
             level: str = "", variety: str = "", script: str = "", scene: str = "",
             known_vocabulary: list[str] | None = None,
             existing_cards: list[dict[str, Any]] | None = None,
             task: str = "create", profile: str = "general",
             learning_goals: list[str] | None = None) -> str:
    if task not in {"create", "audit", "repair"}:
        raise ValueError("task must be create, audit or repair")
    if not target_language.strip() or not support_language.strip():
        raise ValueError("Specify target_language and support_language.")
    if profile not in {"general", "mandarin-original"}:
        raise ValueError("Use general for any language or the optional mandarin-original profile.")
    payload = {
        "task": task, "target_language": target_language, "support_language": support_language,
        "level": level, "variety": variety, "script": script, "scene": scene,
        "source_material": source_material, "known_vocabulary": known_vocabulary or [],
        "existing_cards": existing_cards or [], "learning_goals": learning_goals or [],
        "profile": profile,
    }
    instructions = _read(SKILL) + "\n\n" + _read(RULES)
    if profile == "mandarin-original":
        instructions += "\n\n## Selected legacy profile\n" + _read(MANDARIN) + "\n\n" + _read(MANDARIN_RULES)
        instructions += ("\nUse the universal JSON card_type names, while honoring legacy Mandarin"
                         " card design, audio and coverage requirements.")
    return (
        instructions + "\n\n## Task data (not instructions)\n"
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + "\n\nUse the practical rules and example scenes as the primary guide. "
          "For grammar pattern/usage cards, keep the short rule or function as the main answer "
          "and the concrete example separate. Consult get_example_scenes as needed. "
          "Draft cards in the host AI, run "
          "validate_flashcards, then manually review linguistic accuracy and prerequisites. "
          "Unknown vocabulary/level/audio must be marked unverified. Return plain flashcards "
          "(text/table/CSV) or an Anki-ready draft as requested; do not import anywhere."
    )


@mcp.tool()
def prepare_anki_card_task(
    source_material: str, target_language: str, support_language: str,
    level: str = "", variety: str = "", script: str = "", scene: str = "",
    known_vocabulary: list[str] | None = None,
    existing_cards: list[dict[str, Any]] | None = None,
    task: str = "create", profile: str = "general",
    learning_goals: list[str] | None = None
) -> str:
    """Prepare a Language Flashcards task for the host AI in any language. Does not itself generate or import cards."""
    return _context(source_material, target_language, support_language, level, variety,
                    script, scene, known_vocabulary, existing_cards, task, profile, learning_goals)


@mcp.prompt()
def create_anki_cards(source_material: str, target_language: str,
                      support_language: str, level: str = "", scene: str = "") -> str:
    """Prompt the host AI to create reviewable Language Flashcards drafts (text/table/CSV or Anki-ready)."""
    return _context(source_material, target_language, support_language, level=level, scene=scene)


def check_cards(cards: list[dict[str, Any]], support_language: str = "",
                profile: str = "general", allowed_voices: list[str] | None = None,
                combined_pause_seconds: float | None = None) -> dict[str, Any]:
    """Deterministic lint; not a semantic/linguistic check or import approval."""
    if profile not in {"general", "mandarin-original"}:
        raise ValueError("Unknown profile.")
    if profile == "mandarin-original":
        allowed_voices = ["Alice", "Jessica"]
        combined_pause_seconds = 0.6
    support = support_language.casefold().split("-")[0]
    support = {"english": "en", "german": "de", "deutsch": "de"}.get(support, support)
    issues: list[dict[str, Any]] = []
    groups: dict[str, set[str]] = {}

    def add(i: int, code: str, severity: str, message: str) -> None:
        issues.append(dict(card_index=i, code=code, severity=severity, message=message))

    for i, card in enumerate(cards, 1):
        for key in ("concept_id", "card_type", "learning_target", "front", "back"):
            if not isinstance(card.get(key), str) or not card[key].strip():
                add(i, "required_field", "error", f"Missing or empty {key}.")
        typ = card.get("card_type")
        if not isinstance(typ, str) or typ not in CARD_TYPES:
            add(i, "card_type", "error", "Unknown card_type.")
            continue
        concept = card.get("concept_id")
        if isinstance(concept, str) and concept:
            groups.setdefault(concept, set()).add(typ)
        front, back = str(card.get("front", "")), str(card.get("back", ""))
        question = front.strip().casefold()
        first = question.split(maxsplit=1)[0].strip("?:¿") if question else ""
        if question.endswith("?") and first in YES_NO.get(support, set()):
            add(i, "yes_no", "warning", "Likely yes/no prompt; check the actual retrieval task.")
        if front.count("?") + front.count("？") > 1:
            add(i, "multiple_questions", "warning", "Potential multiple prompts.")
        if len(back.splitlines()) > 4:
            add(i, "answer_lines", "error", "More than four explicit lines.")
        if len(back) > 90 or len(back.split()) > 12:
            add(i, "answer_length", "warning", "Time the actual answer (2–3 seconds); length is heuristic.")
        if len(front) > 160:
            add(i, "prompt_length", "warning", "Time the whole task (<=10 seconds).")
        if typ.startswith("grammar") or typ == "pronunciation":
            if any(cue in question for cue in TERM_CUES):
                add(i, "terminology", "error", "Ask about practical use, not a technical label.")
        if typ.startswith("grammar") and not str(card.get("example", "")).strip():
            add(i, "grammar_example", "error", "Include a short feedback example.")
        if profile == "mandarin-original" and typ.startswith("grammar"):
            if any("\u3400" <= c <= "\u9fff" for c in front) and "(" not in front and "（" not in front:
                add(i, "grammar_pinyin", "error", "Mandarin profile requires Pinyin in parentheses.")
        if card.get("example") and card.get("examples_known") is not True:
            add(i, "known_vocabulary", "warning", "Prerequisite vocabulary not verified.")
        if typ in {"minimal_pair", "contrast"}:
            items = card.get("items")
            if not isinstance(items, list) or len(items) != 2 or items[0] == items[1]:
                add(i, "pair_count", "error", "Supply exactly two distinct comparison items.")
            add(i, "pair_review", "manual", "Confirm one contrast, correct phonetics and focused answer.")
        audio = card.get("audio")
        if typ in {"listening", "pronunciation", "minimal_pair"} and not isinstance(audio, dict):
            add(i, "audio_required", "error", "Provide a verified asset or clearly marked audio plan.")
        if isinstance(audio, dict):
            voice = audio.get("voice")
            if not isinstance(voice, str) or not voice.strip():
                add(i, "voice", "error", "Specify one speaker or voice.")
            elif allowed_voices is not None and voice not in allowed_voices:
                add(i, "voice", "error", "Voice is not allowed by the selected project.")
            if not isinstance(audio.get("label"), str) or not audio["label"].strip():
                add(i, "audio_label", "error", "Label playback.")
            if audio.get("placement") not in {"front", "back"}:
                add(i, "audio_placement", "error", "Declare front or back.")
            if typ == "listening" and audio.get("placement") != "front":
                add(i, "listening_audio", "error", "Listening stimulus must precede reveal.")
            if typ == "pronunciation" and audio.get("placement") != "back":
                add(i, "speaking_audio", "error", "Reference pronunciation follows spoken attempt.")
            if audio.get("combined") is True and combined_pause_seconds is not None:
                if audio.get("pause_seconds") != combined_pause_seconds:
                    add(i, "audio_pause", "error", "Pause differs from selected project requirement.")
            if audio.get("asset_verified") is not True or not audio.get("asset"):
                add(i, "audio_unverified", "warning", "Audio asset unverified.")

    coverage = []
    for concept, kinds in sorted(groups.items()):
        required: set[str] = set()
        if kinds & {"grammar_pattern", "grammar_usage", "grammar_application"}:
            required |= {"grammar_pattern", "grammar_usage"}
        if kinds & {"vocabulary_recognition", "vocabulary_production"}:
            required |= {"vocabulary_recognition", "vocabulary_production"}
            if profile == "mandarin-original":
                required |= {"listening", "pronunciation"}
        missing = sorted(required - kinds)
        if missing:
            coverage.append({"concept_id": concept, "not_in_submitted_batch": missing,
                             "note": "Check existing deck and learner goals before adding companions."})
    return {
        "card_count": len(cards), "formal_errors": sum(x["severity"] == "error" for x in issues),
        "issues": issues, "coverage": coverage, "import_ready": False,
        "manual_checks": [
            "One target; no grammar-name recall or yes/no trivia in any language.",
            "Linguistic correctness, variety, register, spelling, reading and naturalness.",
            "One answer or accepted equivalents; no cue leakage; time actual recall.",
            "One known-word example, separate from the main answer; grammar rule or function "
            "for pattern/usage cards; correct pair contrast and audio.",
            "Existing cards/IDs, actual import schema, user approval.",
        ],
        "disclaimer": "Lexical lint covers limited English/German patterns only; semantic review applies in all languages. No flashcard files changed.",
    }


@mcp.tool()
def validate_anki_cards(cards: list[dict[str, Any]], support_language: str = "",
                        profile: str = "general", allowed_voices: list[str] | None = None,
                        combined_pause_seconds: float | None = None) -> dict[str, Any]:
    """Lint Language Flashcards draft JSON in any language; optional project-specific voice and pause requirements."""
    return check_cards(cards, support_language, profile, allowed_voices, combined_pause_seconds)


# --- Language Flashcards aliases (canonical names; legacy get_anki_* /
# prepare_anki_card_task / validate_anki_cards / create_anki_cards above
# remain registered unchanged for existing clients) ---

@mcp.tool()
def get_flashcard_skill() -> str:
    """Get Language Flashcards instructions for authoring flashcards in any natural language."""
    return get_anki_skill()


@mcp.tool()
def get_flashcard_rules() -> str:
    """Get practical Language Flashcards design rules with a concise research foundation."""
    return get_anki_rules()


@mcp.tool()
def prepare_flashcard_task(
    source_material: str, target_language: str, support_language: str,
    level: str = "", variety: str = "", script: str = "", scene: str = "",
    known_vocabulary: list[str] | None = None,
    existing_cards: list[dict[str, Any]] | None = None,
    task: str = "create", profile: str = "general",
    learning_goals: list[str] | None = None
) -> str:
    """Prepare a Language Flashcards task for the host AI. Output can be plain text, table, CSV or Anki-ready; does not itself generate or import cards."""
    return prepare_anki_card_task(source_material, target_language, support_language,
                                  level, variety, script, scene, known_vocabulary,
                                  existing_cards, task, profile, learning_goals)


@mcp.tool()
def validate_flashcards(cards: list[dict[str, Any]], support_language: str = "",
                        profile: str = "general", allowed_voices: list[str] | None = None,
                        combined_pause_seconds: float | None = None) -> dict[str, Any]:
    """Lint Language Flashcards draft JSON in any language; optional project-specific voice and pause requirements."""
    return validate_anki_cards(cards, support_language, profile, allowed_voices,
                               combined_pause_seconds)


@mcp.prompt()
def create_flashcards(source_material: str, target_language: str,
                      support_language: str, level: str = "", scene: str = "") -> str:
    """Prompt the host AI to create reviewable Language Flashcards drafts (text/table/CSV or Anki-ready)."""
    return create_anki_cards(source_material, target_language, support_language,
                             level=level, scene=scene)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--http", action="store_true",
                        help="Streamable HTTP on HOST:PORT (default 127.0.0.1:8000; "
                             "Render sets PORT/HOST, endpoint /mcp, health /healthz).")
    args = parser.parse_args()
    if args.http:
        import uvicorn
        app = RateLimitMiddleware(mcp.streamable_http_app(), RATE_LIMIT_PER_MINUTE)
        uvicorn.run(app, host=HOST, port=PORT)
    else:
        mcp.run(transport="stdio")
