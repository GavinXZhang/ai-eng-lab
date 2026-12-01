import json
import pytest
import requests

from ai_eng_lab.github_user import fetch_user, save_json, summarize


FAKE_USER = {
    "login": "octocat",
    "name": "The Octocat",
    "public_repos": 8,
    "followers": 100,
    "avatar_url":"https//example.com/cat.png",

}

def test_summarize_keeps_only_four_fields():
    result=summarize(FAKE_USER)
    assert result == {
        "login": "octocat",
        "name": "The Octocat",
        "public_repos": 8,
        "followers": 100,
    }

def test_save_json_writes_a_file_we_can_read_back(tmp_path):
    path = tmp_path / "out.json"
    save_json({"login": "octocat"}, path)
    with open(path) as file:
        assert json.load(file) == {"login": "octocat"}


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} error")

    def json(self):
        return FAKE_USER

def test_fetch_user_raises_when_user_not_found(monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse(404))
    with pytest.raises(requests.HTTPError):
        fetch_user("no-such-user")
