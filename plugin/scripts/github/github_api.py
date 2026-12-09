"""The only part of the script that talks with GitHub over HTTP: address, authentication, errors."""
import json
import urllib.error
import urllib.request

API = "https://api.github.com"
WEB = "https://github.com"


class GitHubError(Exception):
    """A call to GitHub failed. The message says what GitHub answered, never a token or a key."""

    def __init__(self, message: str, status: int = 0):
        super().__init__(message)
        self.status = status


class GitHubClient:
    def __init__(self, url: str = API, authorization: str = "", opener=urllib.request.urlopen):
        self.url = url.rstrip("/")
        self._headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
                         "User-Agent": "pianola", **({"Authorization": authorization} if authorization else {})}
        self._opener = opener

    def get(self, path: str):
        return self.request("GET", path)

    def post(self, path: str, body: dict = None):
        return self.request("POST", path, body)

    def request(self, method: str, path: str, body: dict = None):
        """The answer of GitHub as JSON, or None when it has no body."""
        data = None if body is None else json.dumps(body).encode()
        request = urllib.request.Request(self.url + path, data=data, method=method, headers=self._headers)
        try:
            with self._opener(request) as answer:
                content = answer.read()
        except urllib.error.HTTPError as error:
            raise GitHubError(_describe(error), error.code) from None
        except urllib.error.URLError as error:
            raise GitHubError(f"cannot reach {self.url}: {error.reason}") from None
        return json.loads(content) if content else None


def api_url(environ: dict) -> str:
    return environ.get("PIANOLA_GITHUB_API_URL") or API


def web_url(environ: dict) -> str:
    return environ.get("PIANOLA_GITHUB_WEB_URL") or WEB


def _describe(error: urllib.error.HTTPError) -> str:
    try:
        message = json.loads(error.read() or b"{}").get("message", "")
    except (ValueError, AttributeError):
        message = ""
    return f"GitHub answered {error.code}" + (f": {message}" if message else "")
