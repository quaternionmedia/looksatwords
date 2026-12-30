"""The model generation falls back to is one its license lets anyone use.

The open-license record covers model weights. Mutation: set DEFAULT_MODEL to
`llama3.1`, or to the 3b of the same family, and this fails.
"""

from pathlib import Path

from looksatwords import llm

# Model tag -> SPDX identifier, read from the publisher's own page. A new
# default is added here once its license has been read, for that exact size.
OPEN_MODELS = {
    "qwen2.5-coder:7b": "Apache-2.0",
    "qwen2.5:7b": "Apache-2.0",
}

ROOT = Path(__file__).resolve().parents[2]


def test_the_default_model_is_openly_licensed():
    assert llm.DEFAULT_MODEL in OPEN_MODELS


def test_the_docs_name_the_default_and_no_restricted_model():
    for page in ("README.md", "docs/cli.md", "docs/api.md", "docs/getting-started.md"):
        text = (ROOT / page).read_text(encoding="utf-8")
        assert llm.DEFAULT_MODEL in text, page
        assert "llama3" not in text, page
