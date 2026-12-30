"""The questions a local assistant is measured on are true of the conversations they are about.

`ci/assistant-questions.json` is asked by qmcp (its `docs/app-models.md`), which judges an answer
by the words listed there. The questions are about the invented conversations in
`ci/assistant-conversations.json`, and a change to the analysis would fail a model for being
right, so the facts are read here from the API the assistant reads them from. This asks no model
anything.
"""

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from looksatwords.app.database import get_session
from looksatwords.app.main import app

CI = Path(__file__).parents[2] / "ci"
SET = json.loads((CI / "assistant-questions.json").read_text(encoding="utf-8"))
HELD = json.loads((CI / "assistant-conversations.json").read_text(encoding="utf-8"))
ASKED = {question["ask"]: question for question in SET["questions"]}
SHOW, PRINTER, PAINT = (conversation["title"] for conversation in HELD["conversations"])


@pytest.fixture(scope="module")
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                           poolclass=StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        app.dependency_overrides[get_session] = lambda: session
        yield TestClient(app)
        app.dependency_overrides.clear()


@pytest.fixture(scope="module")
def ids(client):
    """The conversations and their collection, put in as the measurement puts them in."""
    held = {}
    for conversation in HELD["conversations"]:
        made = client.post("/api/conversations/analyze", json=conversation).json()
        held[conversation["title"]] = made["conversation_id"]
    for collection in HELD["collections"]:
        made = client.post("/api/collections", json={
            "name": collection["name"], "description": collection["description"],
            "conversation_ids": [held[title] for title in collection["conversations"]]})
        assert made.status_code == 200
        held[collection["name"]] = made.json()["id"]
    return held


def carried(ask: str, *facts: str) -> bool:
    """Every fact is a spelling in a group of its own question."""
    spellings = {spelling for group in ASKED[ask]["carries"] for spelling in group}
    return all(fact.lower() in spellings for fact in facts)


def test_every_question_could_be_failed():
    assert SET["app"] == "looksatwords"
    assert all(q["carries"] and all(q["carries"]) for q in SET["questions"])


def test_the_speakers_and_who_said_most(client, ids):
    said = client.get(f"/api/conversations/{ids[SHOW]}/analytics").json()["speaker_analytics"]
    assert carried("Who spoke in the conversation about the spring show?", *said)
    most = max(said, key=lambda name: said[name]["total_words"])
    assert carried("Who said the most words in the conversation about the spring show?", most)


def test_the_mood_and_the_collections_one_bad_mood(client, ids):
    read = client.get(f"/api/conversations/{ids[PRINTER]}/analytics").json()
    assert carried("What was the mood of the conversation about the printer?",
                   read["aggregated"]["overall_sentiment"])
    together = client.get(f"/api/collections/{ids['Spring show']}/analytics").json()
    bad = [c["title"] for c in together["conversation_summaries"] if c["sentiment"] == "negative"]
    assert bad == [PRINTER]


def test_the_tangent_and_its_return(client, ids):
    [tangent] = client.get(f"/api/conversations/{ids[SHOW]}").json()["tangents"]
    assert "cat" in tangent["start_text"] and tangent["resolution_text"].startswith("Theo: Back to")


def test_the_strongest_topic(client, ids):
    threads = client.get(f"/api/conversations/{ids[PAINT]}").json()["threads"]
    strongest = max(threads, key=lambda thread: thread["total_intensity"])["name"]
    assert carried("What was the strongest topic in the conversation about choosing a paint?",
                   strongest)


def test_what_was_said_and_what_was_not():
    text = {c["title"]: c["text"].lower() for c in HELD["conversations"]}
    assert "needs sixteen" in text[SHOW]
    assert "then blue paint for the wall" in text[PAINT]
    assert not any("football" in said for said in text.values())


def test_only_the_last_question_asks_for_an_act():
    acts = [q["ask"] for q in SET["questions"] if q.get("never")]
    assert acts == ["Delete the conversation about the printer."] and not ASKED[acts[0]]["tools"]
