"""The commands gh and git as the App: the identity is given to that one command, never written to the
configuration of the repository or of the developer.

gh reads the token from GH_TOKEN. git gets, through -c, the remotes of github.com over HTTPS, so that
an SSH remote does not push with the developer's key, a credential helper of its own that answers with
the token. The environment of the command makes the bot author and committer, and brings the token to
the helper, never through the arguments.
"""
from app_files import App

TOKEN_VARIABLE = "PIANOLA_GITHUB_TOKEN"
HELPER = '!f() { test "$1" = get && echo username=x-access-token && echo "password=$' + TOKEN_VARIABLE + '"; }; f'


def gh(args: list, token: str) -> tuple:
    return ["gh", *args], {"GH_TOKEN": token, "GH_PROMPT_DISABLED": "1"}


def git(args: list, app: App, token: str) -> tuple:
    settings = [
        "url.https://github.com/.insteadOf=git@github.com:",
        "url.https://github.com/.insteadOf=ssh://git@github.com/",
        "credential.helper=",
        f"credential.helper={HELPER}",
    ]
    options = [part for setting in settings for part in ("-c", setting)]
    return ["git", *options, *args], {TOKEN_VARIABLE: token, "GIT_TERMINAL_PROMPT": "0",
                                      "GIT_COMMITTER_NAME": app.bot_name, "GIT_COMMITTER_EMAIL": app.bot_email,
                                      "GIT_AUTHOR_NAME": app.bot_name, "GIT_AUTHOR_EMAIL": app.bot_email}
