"""Upload a local file to a GitHub repository using the GitHub Contents API.

Requirements: Python 3.9+ (standard library only).
Set GITHUB_TOKEN in your environment before running.

Example:
    python github_file_uploader.py ./notes.txt --repo Ty645yyg/My-Projects-In-Python --path Uploads/notes.txt
"""

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


API_ROOT = "https://api.github.com"


def api_request(url, token, method="GET", payload=None):
    data = None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "python-github-file-uploader",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    request = urllib.request.Request(
        url, data=data, headers=headers, method=method
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        try:
            details = json.loads(details).get("message", details)
        except json.JSONDecodeError:
            pass
        raise RuntimeError(f"GitHub API error {error.code}: {details}") from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"Network error: {error.reason}") from error


def upload_file(local_path, repository, remote_path, branch, message, token):
    if "/" not in repository:
        raise ValueError("Repository must use OWNER/REPOSITORY format.")

    with open(local_path, "rb") as file:
        encoded_content = base64.b64encode(file.read()).decode("ascii")

    owner, name = repository.split("/", 1)
    encoded_path = urllib.parse.quote(remote_path.strip("/"), safe="/")
    url = f"{API_ROOT}/repos/{owner}/{name}/contents/{encoded_path}"

    payload = {
        "message": message,
        "content": encoded_content,
        "branch": branch,
    }

    # GitHub requires the current blob SHA when replacing an existing file.
    try:
        _, existing = api_request(url, token)
        payload["sha"] = existing["sha"]
    except RuntimeError as error:
        if "API error 404" not in str(error):
            raise

    _, result = api_request(url, token, method="PUT", payload=payload)
    return result["content"]["html_url"], result["commit"]["sha"]


def main():
    parser = argparse.ArgumentParser(
        description="Upload or update one file in a GitHub repository."
    )
    parser.add_argument("local_file", help="Path to the local file")
    parser.add_argument("--repo", required=True, help="OWNER/REPOSITORY")
    parser.add_argument("--path", required=True, help="Destination path in the repository")
    parser.add_argument("--branch", default="main", help="Target branch (default: main)")
    parser.add_argument("--message", default="Upload file", help="Commit message")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Error: set the GITHUB_TOKEN environment variable first.", file=sys.stderr)
        return 2

    try:
        url, commit = upload_file(
            args.local_file, args.repo, args.path,
            args.branch, args.message, token
        )
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Upload failed: {error}", file=sys.stderr)
        return 1

    print(f"Uploaded successfully: {url}")
    print(f"Commit: {commit}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
