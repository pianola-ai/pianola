import pytest

import operations
from client import JiraError
from conftest import FakeClient


def doc(value):
    return {"type": "doc", "version": 1, "content": [{"type": "paragraph", "content": [{"type": "text", "text": value}]}]}


ISSUE = {"key": "ABC-1", "fields": {
    "summary": "Title", "status": {"name": "To Do"}, "labels": ["risk:low"], "parent": {"key": "ABC-0"},
    "description": doc("Body"),
    "issuelinks": [
        {"type": {"inward": "is blocked by", "outward": "blocks"},
         "inwardIssue": {"key": "ABC-2", "fields": {"status": {"name": "Done"}}}},
        {"type": {"inward": "is blocked by", "outward": "blocks"},
         "outwardIssue": {"key": "ABC-3", "fields": {"status": {"name": "To Do"}}}},
    ]}}


def test_read_issue_gives_the_plain_fields():
    client = FakeClient({("GET", "/issue/ABC-1"): ISSUE})
    assert operations.read_issue(client, "ABC-1") == {
        "key": "ABC-1", "summary": "Title", "status": "To Do", "labels": ["risk:low"], "parent": "ABC-0",
        "description": "Body",
        "issuelinks": [{"relation": "is blocked by", "key": "ABC-2", "status": "Done"},
                       {"relation": "blocks", "key": "ABC-3", "status": "To Do"}]}
    assert client.calls[0][2]["params"]["fields"] == "summary,status,labels,parent,issuelinks,description"


def test_a_missing_parent_and_description_stay_empty():
    client = FakeClient({("GET", "/issue/ABC-1"): {"key": "ABC-1", "fields": {"parent": None, "description": None}}})
    assert operations.read_issue(client, "ABC-1") == {"key": "ABC-1", "parent": None, "description": None}


def test_search_gives_only_the_fields_asked():
    issue = {"key": "ABC-1", "fields": {"summary": "Title", "status": {"name": "To Do"}}}
    client = FakeClient({("GET", "/search/jql"): {"issues": [issue]}})
    found = operations.search(client, "project = ABC", ["summary", "status"])
    assert found == [{"key": "ABC-1", "summary": "Title", "status": "To Do"}]
    assert client.calls[0][2]["params"] == {"jql": "project = ABC", "fields": "summary,status"}


TRANSITIONS = {"transitions": [{"id": "11", "to": {"name": "In Progress"}}, {"id": "31", "to": {"name": "Done"}}]}


def test_transition_by_the_name_of_the_status():
    client = FakeClient({("GET", "/issue/ABC-1/transitions"): TRANSITIONS})
    operations.transition(client, "ABC-1", "in progress")
    assert client.calls[-1] == ("POST", "/issue/ABC-1/transitions", {"body": {"transition": {"id": "11"}}})


def test_transition_to_an_unreachable_status_names_the_reachable_ones():
    client = FakeClient({("GET", "/issue/ABC-1/transitions"): TRANSITIONS})
    with pytest.raises(JiraError, match="can reach Done, In Progress"):
        operations.transition(client, "ABC-1", "Review")


def test_the_blocker_is_the_inward_issue():
    client = FakeClient()
    operations.add_dependency(client, blocker="ABC-2", blocked="ABC-1")
    assert client.calls[0][2]["body"] == {"type": {"name": "Blocks"}, "inwardIssue": {"key": "ABC-2"},
                                          "outwardIssue": {"key": "ABC-1"}}


def test_create_issue_converts_the_description():
    client = FakeClient({("POST", "/issue"): {"key": "ABC-9"}})
    assert operations.create_issue(client, "ABC", "Task", "Fix", "**Why**", ["risk:low"]) == "ABC-9"
    fields = client.calls[0][2]["body"]["fields"]
    assert fields["project"] == {"key": "ABC"} and fields["labels"] == ["risk:low"]
    assert fields["description"]["content"][0]["content"][0]["marks"] == [{"type": "strong"}]


def test_add_comment_converts_the_body():
    client = FakeClient()
    operations.add_comment(client, "ABC-1", "[Developer] PR in review: https://x.io/1")
    body = client.calls[0][2]["body"]["body"]
    assert body["type"] == "doc" and body["content"][0]["content"][1]["marks"][0]["type"] == "link"


def test_list_comments_in_order_with_author_date_and_text():
    comment = {"author": {"displayName": "pianola"}, "created": "2026-12-07T12:41:38.726+0100", "body": doc("Hi")}
    client = FakeClient({("GET", "/issue/ABC-1/comment"): {"comments": [comment]}})
    assert operations.list_comments(client, "ABC-1") == [
        {"author": "pianola", "created": "2026-12-07T12:41:38.726+0100", "body": "Hi"}]
    assert client.calls[0][2]["params"] == {"orderBy": "created"}


@pytest.mark.parametrize("add, remove, expected", [
    (["a"], [], [{"add": "a"}]),
    ([], ["a"], [{"remove": "a"}]),
    (["b"], ["a"], [{"remove": "a"}, {"add": "b"}]),
])
def test_labels_change_without_touching_the_others(add, remove, expected):
    client = FakeClient()
    operations.change_labels(client, "ABC-1", add=add, remove=remove)
    assert client.calls[0] == ("PUT", "/issue/ABC-1", {"body": {"update": {"labels": expected}}})


def test_whoami():
    client = FakeClient({("GET", "/myself"): {"displayName": "pianola", "emailAddress": "p@x", "accountId": "1"}})
    assert operations.whoami(client) == {"name": "pianola", "email": "p@x", "account_id": "1"}


def test_statuses_of_every_issue_type_once():
    client = FakeClient({("GET", "/project/ABC/statuses"): [
        {"statuses": [{"name": "To Do"}, {"name": "Done"}]}, {"statuses": [{"name": "To Do"}, {"name": "Review"}]}]})
    assert operations.statuses(client, "ABC") == ["To Do", "Done", "Review"]


def test_keys_are_escaped_in_the_path():
    client = FakeClient({("GET", "/issue/A%2FB"): ISSUE})
    operations.read_issue(client, "A/B")
    assert client.calls[0][1] == "/issue/A%2FB"
