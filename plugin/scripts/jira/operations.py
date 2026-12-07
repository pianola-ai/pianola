"""The operations of the Jira profile, one for each key, on top of a client.

They return plain data with the texts already converted from ADF, so that an agent reads them as
they are.
"""
from urllib.parse import quote

import adf
from client import JiraError

ISSUE_FIELDS = ("summary", "status", "labels", "parent", "issuelinks", "description")
BLOCKS = "Blocks"


def _issue_path(key: str) -> str:
    return "/issue/" + quote(key, safe="")


def simplify_issue(issue: dict) -> dict:
    """The fields of an issue an agent needs, each in its plainest form."""
    fields = issue.get("fields") or {}
    simple = {"key": issue["key"]}
    converters = {
        "summary": lambda value: value,
        "status": lambda value: value["name"],
        "labels": lambda value: value,
        "parent": lambda value: value["key"],
        "description": adf.to_text,
        "issuelinks": lambda value: [_simplify_link(link) for link in value],
    }
    for name, convert in converters.items():
        if name in fields:
            simple[name] = convert(fields[name]) if fields[name] is not None else None
    return simple


def _simplify_link(link: dict) -> dict:
    if "outwardIssue" in link:
        relation, other = link["type"]["outward"], link["outwardIssue"]
    else:
        relation, other = link["type"]["inward"], link["inwardIssue"]
    return {"relation": relation, "key": other["key"], "status": other["fields"]["status"]["name"]}


def read_issue(client, key: str) -> dict:
    return simplify_issue(client.get(_issue_path(key), {"fields": ",".join(ISSUE_FIELDS)}))


def search(client, jql: str, fields: list) -> list:
    issues = client.pages_by_token("/search/jql", "issues", {"jql": jql, "fields": ",".join(fields)})
    return [simplify_issue(issue) for issue in issues]


def transition(client, key: str, status: str) -> None:
    """Moves the issue to the status with that name, through the transition that leads there."""
    options = client.get(_issue_path(key) + "/transitions")["transitions"]
    chosen = next((option for option in options if option["to"]["name"].casefold() == status.casefold()), None)
    if chosen is None:
        reachable = ", ".join(sorted({option["to"]["name"] for option in options})) or "none"
        raise JiraError(f"{key} cannot move to {status!r}: from its current status it can reach {reachable}")
    client.post(_issue_path(key) + "/transitions", {"transition": {"id": chosen["id"]}})


def add_dependency(client, blocker: str, blocked: str) -> None:
    """Declares that blocker blocks blocked: the inward issue is the one that blocks."""
    client.post("/issueLink", {"type": {"name": BLOCKS}, "inwardIssue": {"key": blocker},
                               "outwardIssue": {"key": blocked}})


def create_issue(client, project: str, issue_type: str, summary: str, description: str, labels: list) -> str:
    fields = {"project": {"key": project}, "issuetype": {"name": issue_type}, "summary": summary,
              "description": adf.from_markdown(description), "labels": labels}
    return client.post("/issue", {"fields": fields})["key"]


def add_comment(client, key: str, body: str) -> None:
    client.post(_issue_path(key) + "/comment", {"body": adf.from_markdown(body)})


def list_comments(client, key: str) -> list:
    comments = client.pages_by_offset(_issue_path(key) + "/comment", "comments", {"orderBy": "created"})
    return [{"author": comment["author"]["displayName"], "created": comment["created"],
             "body": adf.to_text(comment.get("body"))} for comment in comments]


def change_labels(client, key: str, add: list = (), remove: list = ()) -> None:
    """Adds and removes labels, leaving the other labels of the issue as they are."""
    operations = [{"remove": label} for label in remove] + [{"add": label} for label in add]
    client.put(_issue_path(key), {"update": {"labels": operations}})


def whoami(client) -> dict:
    me = client.get("/myself")
    return {"name": me["displayName"], "email": me.get("emailAddress"), "account_id": me["accountId"]}


def project(client, key: str) -> dict:
    found = client.get("/project/" + quote(key, safe=""))
    return {"key": found["key"], "name": found["name"]}


def statuses(client, project_key: str) -> list:
    """The names of the statuses of the project's workflows, each once, in the order Jira gives."""
    names = []
    for issue_type in client.get("/project/" + quote(project_key, safe="") + "/statuses"):
        for status in issue_type["statuses"]:
            if status["name"] not in names:
                names.append(status["name"])
    return names
