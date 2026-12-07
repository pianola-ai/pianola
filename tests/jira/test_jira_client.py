import base64

import pytest

import client as jira_client
from client import JiraClient, JiraError, base_url, read_cloud_id
from credentials import Credentials

USER = Credentials("bot@example.invalid", "secret-token")
SERVICE = Credentials("svc@example.invalid", "secret-token", "service_account")


def test_a_user_token_calls_the_site():
    assert base_url("https://x.atlassian.net/", "", USER) == "https://x.atlassian.net"


def test_a_service_account_calls_the_gateway():
    assert base_url("https://x.atlassian.net", "abc-123", SERVICE) == "https://api.atlassian.com/ex/jira/abc-123"


def test_a_service_account_without_cloud_id_stops():
    with pytest.raises(JiraError, match="tracker.cloud_id"):
        base_url("https://x.atlassian.net", "", SERVICE)


def test_a_user_token_without_site_stops():
    with pytest.raises(JiraError, match="tracker.site"):
        base_url("", "", USER)


def test_basic_authentication_with_email_and_token(fake_jira):
    fake_jira.routes[("GET", "/rest/api/3/myself")] = (200, {"accountId": "1"})
    assert JiraClient(fake_jira.url, USER).get("/myself") == {"accountId": "1"}
    sent = fake_jira.requests[0]["headers"]["Authorization"]
    assert base64.b64decode(sent.removeprefix("Basic ")).decode() == "bot@example.invalid:secret-token"


def test_a_body_is_sent_as_json_and_an_empty_answer_is_none(fake_jira):
    fake_jira.routes[("PUT", "/rest/api/3/issue/A-1")] = (204, None)
    assert JiraClient(fake_jira.url, USER).put("/issue/A-1", {"update": {}}) is None
    assert fake_jira.requests[0]["body"] == {"update": {}}


@pytest.mark.parametrize("status, answer, message", [
    (401, {}, "401 \\(the email or the token"),
    (404, {"errorMessages": ["Issue does not exist"]}, "404: Issue does not exist"),
    (400, {"errors": {"labels": "bad"}}, "400: labels: bad"),
])
def test_errors_say_what_jira_answered(fake_jira, status, answer, message):
    fake_jira.routes[("GET", "/rest/api/3/myself")] = (status, answer)
    with pytest.raises(JiraError, match=message) as raised:
        JiraClient(fake_jira.url, USER).get("/myself")
    assert raised.value.status == status and "secret-token" not in str(raised.value)


def test_an_unreachable_site():
    with pytest.raises(JiraError, match="cannot reach http://127.0.0.1:9/rest/api/3/myself"):
        JiraClient("http://127.0.0.1:9", USER).get("/myself")


def test_pages_by_offset_until_the_total(fake_jira, monkeypatch):
    monkeypatch.setattr(jira_client, "PAGE_SIZE", 2)
    items = [{"n": n} for n in range(5)]

    def page(request):
        start = int(request["query"]["startAt"][0])
        return 200, {"comments": items[start:start + 2], "total": len(items)}

    fake_jira.routes[("GET", "/rest/api/3/issue/A-1/comment")] = page
    assert JiraClient(fake_jira.url, USER).pages_by_offset("/issue/A-1/comment", "comments") == items
    assert len(fake_jira.requests) == 3


def test_pages_by_token_until_there_is_none(fake_jira):
    pages = {None: {"issues": [{"key": "A-1"}], "nextPageToken": "t2"}, "t2": {"issues": [{"key": "A-2"}]}}
    fake_jira.routes[("GET", "/rest/api/3/search/jql")] = (
        lambda request: (200, pages[request["query"].get("nextPageToken", [None])[0]]))
    found = JiraClient(fake_jira.url, USER).pages_by_token("/search/jql", "issues", {"jql": "x"})
    assert found == [{"key": "A-1"}, {"key": "A-2"}]


def test_the_cloud_id_of_a_site(fake_jira):
    fake_jira.routes[("GET", "/_edge/tenant_info")] = (200, {"cloudId": "abc-123"})
    assert read_cloud_id(fake_jira.url + "/") == "abc-123"
    assert "Authorization" not in fake_jira.requests[0]["headers"]
