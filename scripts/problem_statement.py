"""Extract the readable problem statement from an AtCoder task page."""

from http.cookiejar import LWPCookieJar, LoadError
import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup, Tag
from onlinejudge_command.utils import default_cookie_path


def render_statement(html, url):
    soup = BeautifulSoup(html, "html.parser")
    statement = soup.select_one("#task-statement")
    if statement is None:
        raise ValueError("問題文が見つかりません。問題の公開状況とログイン状態を確認してください。")

    language = statement.select_one(".lang-ja") or statement.select_one(".lang-en") or statement
    for element in language.select("script, style, iframe, form"):
        element.decompose()
    for element in language.select("[href], [src]"):
        for attr in ("href", "src"):
            if element.has_attr(attr):
                element[attr] = urljoin(url, element[attr])
    for variable in language.select("var"):
        variable.name = "code"

    title = soup.title.get_text(strip=True) if soup.title else "AtCoder problem"
    blocks = [f"# {title}", f"[AtCoder]({url})"]
    sections = language.find_all("section")
    if not sections:
        raise ValueError("問題文のセクションが見つかりません。")

    for section in sections:
        for child in section.children:
            if isinstance(child, Tag) and child.name in ("h2", "h3", "h4"):
                blocks.append("## " + child.get_text(strip=True))
            elif isinstance(child, Tag) and child.name == "pre":
                content = child.get_text().removeprefix("\n").removesuffix("\n")
                longest = max((len(match) for match in re.findall(r"`+", content)), default=0)
                fence = "`" * max(3, longest + 1)
                blocks.append(f"{fence}text\n{content}\n{fence}")
            elif str(child).strip():
                blocks.append(str(child).strip())
    return "\n\n".join(blocks) + "\n"


def fetch_statement(url):
    with requests.Session() as session:
        # Reuse the saved oj session without modifying the cookie file.
        if default_cookie_path.is_file():
            cookies = LWPCookieJar(str(default_cookie_path))
            try:
                cookies.load(ignore_discard=True)
            except (OSError, LoadError):
                pass
            else:
                session.cookies.update(cookies)

        response = session.get(url, timeout=20)
        response.raise_for_status()
        return render_statement(response.text, url)
