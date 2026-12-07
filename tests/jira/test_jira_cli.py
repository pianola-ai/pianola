"""The script as the agents run it: python3 <plugin folder>/scripts/jira, from a worktree, against a fake Jira."""
import json
import subprocess
import sys

from conftest import SCRIPT


def run(project, fake_jira, *args, environ=None):
    command = [sys.executable, str(SCRIPT), "--site", fake_jira.url, *args]
    return subprocess.run(command, cwd=project / "worktree", capture_output=True, text=True,
                          env={"PATH": "/usr/bin:/bin", **(environ or {})})


def test_whoami_from_a_worktree(project, fake_jira):
    fake_jira.routes[("GET", "/rest/api/3/myself")] = (200, {"displayName": "pianola", "accountId": "1"})
    result = run(project, fake_jira, "whoami")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["name"] == "pianola"


def test_a_comment_from_a_file(project, fake_jira, tmp_path):
    fake_jira.routes[("POST", "/rest/api/3/issue/A-1/comment")] = (201, {"id": "1"})
    body = tmp_path / "body.md"
    body.write_text("**[Developer] PR in review:** https://x.io/1", encoding="utf-8")
    result = run(project, fake_jira, "comment", "create", "A-1", "--body-file", str(body))
    assert (result.returncode, result.stdout.strip()) == (0, "comment added to A-1")
    assert fake_jira.requests[0]["body"]["body"]["type"] == "doc"


def test_labels_replace(project, fake_jira):
    fake_jira.routes[("PUT", "/rest/api/3/issue/A-1")] = (204, None)
    result = run(project, fake_jira, "label", "replace", "A-1", "--from", "risk:low", "--to", "risk:high")
    assert result.returncode == 0, result.stderr
    assert fake_jira.requests[0]["body"] == {"update": {"labels": [{"remove": "risk:low"}, {"add": "risk:high"}]}}


def test_an_answer_of_jira_exits_with_1(project, fake_jira):
    fake_jira.routes[("GET", "/rest/api/3/myself")] = (401, {})
    result = run(project, fake_jira, "whoami")
    assert result.returncode == 1 and "401" in result.stderr and "secret-token" not in result.stderr


def test_missing_credentials_exit_with_2(project, fake_jira):
    (project / "main" / ".pianola" / "local" / "jira.json").unlink()
    result = run(project, fake_jira, "whoami")
    assert result.returncode == 2 and "PIANOLA_JIRA_TOKEN" in result.stderr


def test_the_environment_gives_the_account(project, fake_jira):
    fake_jira.routes[("GET", "/rest/api/3/myself")] = (200, {"displayName": "ci", "accountId": "2"})
    run(project, fake_jira, "whoami", environ={"PIANOLA_JIRA_EMAIL": "ci@x", "PIANOLA_JIRA_TOKEN": "t"})
    assert fake_jira.requests[0]["headers"]["Authorization"] == "Basic Y2lAeDp0"


def test_cloud_id_needs_no_credentials(project, fake_jira):
    (project / "main" / ".pianola" / "local" / "jira.json").unlink()
    fake_jira.routes[("GET", "/_edge/tenant_info")] = (200, {"cloudId": "abc-123"})
    result = run(project, fake_jira, "cloud-id")
    assert (result.returncode, result.stdout.strip()) == (0, "abc-123")
