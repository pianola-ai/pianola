"""The command line of the script.

  gh <arguments>       runs gh as the App of the account of the project
  git <arguments>      runs git as the App: push over HTTPS with its token, commits by its bot
  identity             checks the App on the repository of origin and prints the name of its bot
  register             registers the App of the account with the manifest flow, if it has none
  installation         reads the installation of the App and the id of its bot, after the install

Errors go to the standard error, with exit code 1 for an answer of GitHub and 2 for a problem of
setup or of the command line. gh and git exit with their own code. No token or key is ever printed.
"""
import argparse
import subprocess
import sys
import urllib.request
from pathlib import Path

import app_files
import registration
import wrapper
from app_files import SetupError
from app_token import installation_token
from github_api import GitHubClient, GitHubError, api_url, web_url


def main(argv: list, environ: dict, cwd: Path, opener=urllib.request.urlopen, run=subprocess.run,
         out=sys.stdout, err=sys.stderr) -> int:
    try:
        if argv and argv[0] in ("gh", "git"):
            return _wrap(argv[0], argv[1:], environ, cwd, opener, run)
        args = _parser().parse_args(argv)
        return args.run(args, environ, cwd, opener, run, out)
    except SetupError as error:
        print(f"github: {error}", file=err)
        return 2
    except GitHubError as error:
        print(f"github: {error}", file=err)
        return 1


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="github", description="The identity of Pianola on GitHub, a GitHub App.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("identity").set_defaults(run=_identity)
    for name, run in (("register", _register), ("installation", _installation)):
        command = commands.add_parser(name)
        command.add_argument("--account", default="", help="the GitHub account; by default the owner of origin")
        command.set_defaults(run=run)
    return parser


def _app(environ: dict, cwd: Path, run):
    owner, name = app_files.repository(cwd, run)
    return app_files.load(app_files.account_folder(environ, owner)), owner, name


def _wrap(tool: str, args: list, environ: dict, cwd: Path, opener, run) -> int:
    app, _, _ = _app(environ, cwd, run)
    token = installation_token(app, api_url(environ), opener, run=run)
    command, extra = wrapper.gh(args, token) if tool == "gh" else wrapper.git(args, app, token)
    try:
        return run(command, cwd=cwd, env={**environ, **extra}).returncode
    except FileNotFoundError:
        raise SetupError(f"{tool} is not installed") from None


def _identity(args, environ, cwd, opener, run, out) -> int:
    app, owner, name = _app(environ, cwd, run)
    token = installation_token(app, api_url(environ), opener, run=run)
    try:
        GitHubClient(api_url(environ), "Bearer " + token, opener).get(f"/repos/{owner}/{name}")
    except GitHubError as error:
        if error.status != 404:
            raise
        raise GitHubError(f"the GitHub App {app.slug} is installed on {owner} but cannot see {owner}/{name}:"
                          f" add the repository to the installation") from None
    print(app.bot_name, file=out)
    return 0


def _account(args, cwd, run) -> str:
    return args.account or app_files.repository(cwd, run)[0]


def _register(args, environ, cwd, opener, run, out) -> int:
    account = _account(args, cwd, run)
    folder = app_files.account_folder(environ, account)
    kind = registration.account_kind(account, api_url(environ), opener)
    values = app_files.read_json(folder / app_files.APP_FILE)
    if values.get("slug") and (folder / app_files.KEY_FILE).exists():
        print(f"the GitHub App {values['slug']} of {account} is already registered", file=out)
    else:
        values = registration.register(folder, account, kind, url=api_url(environ), web=web_url(environ),
                                       opener=opener, announce=lambda line: print(line, file=out, flush=True))
        print(f"the GitHub App {values['slug']} of {account} is registered", file=out)
    if values.get("installation_id"):
        link = registration.installation_settings_url(account, kind, values["installation_id"], web_url(environ))
        print(f"add the repository to its installation, if it is not there: {link}", file=out)
    else:
        print(f"install it on the repositories of the project: {registration.install_url(values['slug'], web_url(environ))}",
              file=out)
    return 0


def _installation(args, environ, cwd, opener, run, out) -> int:
    account = _account(args, cwd, run)
    values = registration.installation(app_files.account_folder(environ, account), account, api_url(environ),
                                       opener, run)
    print(f"the GitHub App {values['slug']} is installed on {account}: it acts as {values['slug']}[bot]", file=out)
    return 0
