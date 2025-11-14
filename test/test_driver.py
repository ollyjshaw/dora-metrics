from dataclasses import dataclass
from datetime import datetime

from dora_beta.driver import earliest_commit

@dataclass
class FakeCommit:
    id: int
    committed_date: str

early_date = datetime(2021, 10, 27)
later_date = datetime(2022, 10, 27)
earlier = FakeCommit(1, str(early_date))
later = FakeCommit(1, str(later_date))


def test_find_first_commit():
    commits = [earlier, later]
    first = earliest_commit(commits)
    assert first == early_date


def test_find_first_commit():
    commits = [later, earlier]
    first = earliest_commit(commits)
    assert first == early_date
