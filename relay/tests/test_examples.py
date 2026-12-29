import json
from pathlib import Path

import pytest

EXAMPLES = sorted((Path(__file__).parents[2] / "protocol" / "examples").glob("*.json"))


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_example_has_common_fields(path: Path) -> None:
    message = json.loads(path.read_text(encoding="utf-8"))
    assert message["type"] == path.stem
    assert message["v"] == 1
    assert isinstance(message["seq"], int)
