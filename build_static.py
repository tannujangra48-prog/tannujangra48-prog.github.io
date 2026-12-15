from pathlib import Path
from shutil import copytree

from app import app


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "dist"


def main() -> None:
    response = app.test_client().get("/")
    if response.status_code != 200:
        raise RuntimeError(f"Portfolio render failed with HTTP {response.status_code}")

    html = response.get_data(as_text=True).replace('="/static/', '="./static/')
    if '="/static/' in html:
        raise RuntimeError("Static export contains a root-relative asset URL")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "index.html").write_text(html, encoding="utf-8")
    copytree(
        ROOT / "static" / "project-previews",
        OUTPUT / "static" / "project-previews",
        dirs_exist_ok=True,
    )
    print(f"Static portfolio built at {OUTPUT}")


if __name__ == "__main__":
    main()
