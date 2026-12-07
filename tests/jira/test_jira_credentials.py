import json

import pytest

import credentials
from credentials import CredentialsError


def test_found_from_the_main_checkout_and_from_a_worktree(project):
    expected = (project / "main" / ".pianola" / "local").resolve()
    assert credentials.local_folder(project / "main").resolve() == expected
    assert credentials.local_folder(project / "worktree").resolve() == expected


def test_outside_a_repository(tmp_path):
    with pytest.raises(CredentialsError, match="not inside a git repository"):
        credentials.local_folder(tmp_path)


def test_read_from_the_file(tmp_path):
    (tmp_path / "jira.json").write_text(json.dumps({"email": "a@x", "token": "t", "token_type": "service_account"}))
    account = credentials.load(tmp_path, {})
    assert (account.email, account.token, account.is_service_account) == ("a@x", "t", True)


def test_the_token_type_defaults_to_an_api_token(tmp_path):
    (tmp_path / "jira.json").write_text(json.dumps({"email": "a@x", "token": "t"}))
    assert credentials.load(tmp_path, {}).token_type == "api_token"


def test_the_environment_replaces_each_field(tmp_path):
    (tmp_path / "jira.json").write_text(json.dumps({"email": "a@x", "token": "t"}))
    account = credentials.load(tmp_path, {"PIANOLA_JIRA_TOKEN": "from-env"})
    assert (account.email, account.token) == ("a@x", "from-env")


def test_the_environment_alone_is_enough(tmp_path):
    account = credentials.load(tmp_path, {"PIANOLA_JIRA_EMAIL": "b@x", "PIANOLA_JIRA_TOKEN": "t"})
    assert account.email == "b@x"


@pytest.mark.parametrize("content, message", [
    (None, "missing email and token"),
    ({"email": "a@x"}, "missing token"),
    ({"email": "a@x", "token": "t", "token_type": "oauth"}, "token_type is 'oauth'"),
    ("not json", "not valid JSON"),
    ([], "must hold a JSON object"),
])
def test_an_incomplete_bundle_says_what_to_fix(tmp_path, content, message):
    if content is not None:
        (tmp_path / "jira.json").write_text(content if isinstance(content, str) else json.dumps(content))
    with pytest.raises(CredentialsError, match=message):
        credentials.load(tmp_path, {})


def test_the_token_never_shows(tmp_path):
    (tmp_path / "jira.json").write_text(json.dumps({"email": "a@x", "token": "secret-token"}))
    assert "secret-token" not in repr(credentials.load(tmp_path, {}))
