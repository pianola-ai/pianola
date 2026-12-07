"""The only part of the script that talks with Jira: address, authentication, pagination, errors."""
import base64
import json
import urllib.error
import urllib.parse
import urllib.request

from credentials import Credentials

GATEWAY = "https://api.atlassian.com/ex/jira/{cloud_id}"
API = "/rest/api/3"
PAGE_SIZE = 100


class JiraError(Exception):
    """A call to Jira failed. The message says what Jira answered, never the token."""

    def __init__(self, message: str, status: int = 0):
        super().__init__(message)
        self.status = status


def base_url(site: str, cloud_id: str, credentials: Credentials) -> str:
    """The site for a user's token, the gateway for a service account, whose token the site refuses."""
    if credentials.is_service_account:
        if not cloud_id:
            raise JiraError("a service account calls Jira through the gateway, which needs tracker.cloud_id:"
                            " run the setup again to write it in .pianola/config.yaml")
        return GATEWAY.format(cloud_id=cloud_id)
    if not site:
        raise JiraError("the site of Jira is missing: set tracker.site in .pianola/config.yaml")
    return site.rstrip("/")


def read_cloud_id(site: str, opener=urllib.request.urlopen) -> str:
    """The id of a Jira site, which the gateway needs. The site gives it without authentication."""
    with _open(opener, urllib.request.Request(site.rstrip("/") + "/_edge/tenant_info")) as response:
        return json.load(response)["cloudId"]


class JiraClient:
    def __init__(self, url: str, credentials: Credentials, opener=urllib.request.urlopen):
        self.url = url + API
        pair = f"{credentials.email}:{credentials.token}".encode()
        self._headers = {"Authorization": "Basic " + base64.b64encode(pair).decode(),
                         "Accept": "application/json", "Content-Type": "application/json"}
        self._opener = opener

    def get(self, path: str, params: dict = None):
        return self.request("GET", path, params=params)

    def post(self, path: str, body: dict):
        return self.request("POST", path, body=body)

    def put(self, path: str, body: dict):
        return self.request("PUT", path, body=body)

    def request(self, method: str, path: str, params: dict = None, body: dict = None):
        """The answer of Jira as JSON, or None when it has no body."""
        url = self.url + path + ("?" + urllib.parse.urlencode(params) if params else "")
        data = None if body is None else json.dumps(body).encode()
        with _open(self._opener, urllib.request.Request(url, data=data, method=method, headers=self._headers)) as answer:
            content = answer.read()
        return json.loads(content) if content else None

    def pages_by_offset(self, path: str, items: str, params: dict = None) -> list:
        """Every item of a list that Jira pages with startAt and total, such as the comments."""
        found, start = [], 0
        while True:
            page = self.get(path, {**(params or {}), "startAt": start, "maxResults": PAGE_SIZE})
            found.extend(page[items])
            start += len(page[items])
            if not page[items] or start >= page["total"]:
                return found

    def pages_by_token(self, path: str, items: str, params: dict) -> list:
        """Every item of a list that Jira pages with nextPageToken, such as a JQL search."""
        found, token = [], None
        while True:
            page = self.get(path, {**params, "maxResults": PAGE_SIZE, **({"nextPageToken": token} if token else {})})
            found.extend(page[items])
            token = page.get("nextPageToken")
            if not token:
                return found


def _open(opener, request):
    try:
        return opener(request)
    except urllib.error.HTTPError as error:
        raise JiraError(_describe(error), error.code) from None
    except urllib.error.URLError as error:
        raise JiraError(f"cannot reach {request.full_url.split('?')[0]}: {error.reason}") from None


def _describe(error: urllib.error.HTTPError) -> str:
    try:
        answer = json.loads(error.read() or b"{}")
    except ValueError:
        answer = {}
    details = list(answer.get("errorMessages") or []) + [f"{k}: {v}" for k, v in (answer.get("errors") or {}).items()]
    hint = {401: " (the email or the token of .pianola/local/jira.json is wrong or expired)",
            403: " (the account cannot do this in the project)"}.get(error.code, "")
    return f"Jira answered {error.code}{hint}" + (": " + "; ".join(details) if details else "")
