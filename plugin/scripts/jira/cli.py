"""The command line of the script: reads the arguments, runs one operation and prints its outcome.

Reads print JSON, writes print one line. Errors go to the standard error with exit code 1 for an
answer of Jira and 2 for a problem of configuration or of the command line.
"""
import argparse
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

import credentials
import operations
from client import JiraClient, JiraError, base_url, read_cloud_id


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="jira", description="The Jira profile of Pianola, on the REST API.")
    parser.add_argument("--site", default="", help="the site of Jira, the value of tracker.site")
    parser.add_argument("--cloud-id", default="", help="the id of the site, the value of tracker.cloud_id")
    groups = parser.add_subparsers(dest="group", required=True)

    issue = groups.add_parser("issue").add_subparsers(dest="action", required=True)
    _command(issue, "read", _read_issue).add_argument("key")
    move = _command(issue, "transition", _transition)
    move.add_argument("key")
    move.add_argument("--status", required=True)
    create = _command(issue, "create", _create_issue)
    create.add_argument("--project", required=True)
    create.add_argument("--type", default="Task")
    create.add_argument("--summary", required=True)
    create.add_argument("--description-file", required=True, type=Path)
    create.add_argument("--label", action="append", default=[])
    link = _command(issue, "link", _add_dependency)
    link.add_argument("--blocker", required=True)
    link.add_argument("--blocked", required=True)
    search = _command(issue, "search", _search)
    search.add_argument("--jql", required=True)
    search.add_argument("--fields", default="summary,status,labels")

    comment = groups.add_parser("comment").add_subparsers(dest="action", required=True)
    write = _command(comment, "create", _add_comment)
    write.add_argument("key")
    write.add_argument("--body-file", required=True, type=Path)
    _command(comment, "list", _list_comments).add_argument("key")

    label = groups.add_parser("label").add_subparsers(dest="action", required=True)
    for action in ("add", "remove"):
        change = _command(label, action, _change_label)
        change.add_argument("key")
        change.add_argument("--label", required=True)
    replace = _command(label, "replace", _replace_label)
    replace.add_argument("key")
    replace.add_argument("--from", dest="old", required=True)
    replace.add_argument("--to", dest="new", required=True)

    project = groups.add_parser("project").add_subparsers(dest="action", required=True)
    _command(project, "view", _project).add_argument("key")
    _command(project, "statuses", _statuses).add_argument("key")

    groups.add_parser("whoami").set_defaults(run=_whoami)
    groups.add_parser("cloud-id").set_defaults(run=None)
    return parser


def _command(actions, name: str, run):
    command = actions.add_parser(name)
    command.set_defaults(run=run)
    return command


def _read_issue(client, args):
    return operations.read_issue(client, args.key)


def _transition(client, args):
    operations.transition(client, args.key, args.status)
    return f"{args.key} moved to {args.status}"


def _create_issue(client, args):
    description = args.description_file.read_text(encoding="utf-8")
    return operations.create_issue(client, args.project, args.type, args.summary, description, args.label)


def _add_dependency(client, args):
    operations.add_dependency(client, args.blocker, args.blocked)
    return f"{args.blocker} blocks {args.blocked}"


def _search(client, args):
    return operations.search(client, args.jql, [name.strip() for name in args.fields.split(",") if name.strip()])


def _add_comment(client, args):
    operations.add_comment(client, args.key, args.body_file.read_text(encoding="utf-8"))
    return f"comment added to {args.key}"


def _list_comments(client, args):
    return operations.list_comments(client, args.key)


def _change_label(client, args):
    operations.change_labels(client, args.key, **{args.action: [args.label]})
    return f"label {args.label} {'added to' if args.action == 'add' else 'removed from'} {args.key}"


def _replace_label(client, args):
    operations.change_labels(client, args.key, add=[args.new], remove=[args.old])
    return f"label {args.old} replaced with {args.new} on {args.key}"


def _project(client, args):
    return operations.project(client, args.key)


def _statuses(client, args):
    return operations.statuses(client, args.key)


def _whoami(client, args):
    return operations.whoami(client)


def main(argv, environ, cwd: Path, opener=urllib.request.urlopen, run=subprocess.run, out=sys.stdout,
         err=sys.stderr) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.run is None:
            outcome = read_cloud_id(_required_site(args.site), opener)
        else:
            account = credentials.load(credentials.local_folder(cwd, run), environ)
            client = JiraClient(base_url(args.site, args.cloud_id, account), account, opener)
            outcome = args.run(client, args)
    except credentials.CredentialsError as error:
        print(f"error: {error}", file=err)
        return 2
    except JiraError as error:
        print(f"error: {error}", file=err)
        return 1
    except OSError as error:
        print(f"error: {error}", file=err)
        return 2
    print(outcome if isinstance(outcome, str) else json.dumps(outcome, ensure_ascii=False, indent=1), file=out)
    return 0


def _required_site(site: str) -> str:
    if not site:
        raise JiraError("cloud-id needs --site")
    return site
