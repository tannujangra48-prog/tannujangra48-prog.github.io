<<<<<<< HEAD
"""List recent public repositories for a GitHub username using the public API."""

import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def get_repositories(username):
    if not username or any(character not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
                           for character in username):
        raise ValueError("Enter a valid GitHub username.")

    request = Request(
        f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Public-GitHub-Repository-Explorer",
        },
    )
    try:
        with urlopen(request, timeout=10) as response:
            repositories = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise RuntimeError(f"GitHub returned HTTP {error.code}.") from error
    except (URLError, TimeoutError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Could not load repositories: {error}") from error

    if not isinstance(repositories, list):
        raise RuntimeError("GitHub returned an unexpected response.")
    return [
        repository
        for repository in repositories
        if isinstance(repository, dict) and not repository.get("fork")
    ]


def main():
    username = sys.argv[1] if len(sys.argv) > 1 else input("GitHub username: ").strip()
    try:
        repositories = get_repositories(username)
    except (ValueError, RuntimeError) as error:
        print(error)
        return

    for repository in repositories:
        language = repository.get("language") or "Not specified"
        stars = repository.get("stargazers_count", 0)
        print(f"{repository['name']} | {language} | {stars} stars")
        print(f"  {repository['html_url']}")
    if not repositories:
        print("No public non-fork repositories found.")


if __name__ == "__main__":
    main()
=======
"""List recent public repositories for a GitHub username using the public API."""

import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def get_repositories(username):
    if not username or any(character not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"
                           for character in username):
        raise ValueError("Enter a valid GitHub username.")

    request = Request(
        f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Public-GitHub-Repository-Explorer",
        },
    )
    try:
        with urlopen(request, timeout=10) as response:
            repositories = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise RuntimeError(f"GitHub returned HTTP {error.code}.") from error
    except (URLError, TimeoutError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Could not load repositories: {error}") from error

    if not isinstance(repositories, list):
        raise RuntimeError("GitHub returned an unexpected response.")
    return [
        repository
        for repository in repositories
        if isinstance(repository, dict) and not repository.get("fork")
    ]


def main():
    username = sys.argv[1] if len(sys.argv) > 1 else input("GitHub username: ").strip()
    try:
        repositories = get_repositories(username)
    except (ValueError, RuntimeError) as error:
        print(error)
        return

    for repository in repositories:
        language = repository.get("language") or "Not specified"
        stars = repository.get("stargazers_count", 0)
        print(f"{repository['name']} | {language} | {stars} stars")
        print(f"  {repository['html_url']}")
    if not repositories:
        print("No public non-fork repositories found.")


if __name__ == "__main__":
    main()
>>>>>>> origin/main
