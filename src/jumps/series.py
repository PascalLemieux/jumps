"""The series at a glance: the bio, the list of posts, the notebook header and its text.

Every notebook opens the same way: a title cell, a code cell that shows the
bio with ``series.say_bio()``, and a cell with the pitch and the table of
posts. The bio is written once, in ``BIO`` below, and each notebook shows it
when it runs. The title and the table are generated here too: after editing
them, run ``python tools/stamp_headers.py`` to refresh every notebook.

``Text`` keeps the sentences of a notebook that quote its results in step with
the tables: the numbers are filled in when the notebook runs.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

TEXT = Path(__file__).resolve().parents[2] / "notebooks" / "text"
POSTS_DIR = Path(__file__).resolve().parents[2] / "posts"
LINKEDIN_LIMIT = 3000      # characters in one LinkedIn post

LINKEDIN = "https://linkedin.com/in/pascal-lemieux"
GITHUB = "https://github.com/PascalLemieux/jumps"

BIO = (
    "Pascal Lemieux is a cross-asset quant with 20 years experience across J.P. Morgan, RBC, "
    "Société Générale, Numerix and First Abu Dhabi Bank, spanning structured products, derivatives "
    "pricing, volatility modelling and investment strategies. He now focuses on digital-asset "
    "derivatives: crypto options, volatility surfaces and hedging, including deep reinforcement "
    "learning for hedging and execution, work he began as co-founder of Affresco, a crypto-option "
    "market making startup. M.Sc. Financial Mathematics, Bayes Business School, and M.Sc. in "
    "Electrical and B.Eng. in Engineering Physics at Laval University."
)

PITCH = (
    "This series tests what the jump literature claims against crypto market data, from 1-minute "
    "bars to tick trades. Every result is reproducible from the code in this repo. It went looking "
    "for jumps and found fast volatility. Every post asks the same question of a different effect: "
    "**is it real, or is it the measurement?**"
)

# (number, title, notebook stem or None when the notebook is not built yet)
POSTS: list[tuple[int, str, str | None]] = [
    (1, 'Most "jumps" are not jumps', "01_jumps_vs_vol_bursts"),
    (2, "Intraday seasonality and false jumps", "02_intraday_seasonality"),
    (3, "Bid-ask bounce and microstructure noise", "03_microstructure_noise"),
    (4, "Finite or infinite activity", "04_jump_activity"),
    (5, "What your hedge is really exposed to", "05_hedging_error"),
    (6, "Is volatility rough?", "06_rough_volatility"),
    (7, "Jumps or roughness in the smile?", "07_smile_term_structure"),
    (8, "What the option seller is paid for", "08_seller_premium"),
    (9, "Do volatility bursts cluster and spread?", "09_clustering_and_contagion"),
]


def bio_markdown() -> str:
    """The bio and the links, as a Markdown quote. The one place they are put together."""
    return "\n".join([
        f"> {BIO}",
        ">",
        f"> [LinkedIn]({LINKEDIN}) · [GitHub]({GITHUB}) · [The series]({GITHUB}#the-series)",
    ])


def say_bio() -> None:
    """Show the bio and the links under the current cell, the same in every notebook."""
    from IPython.display import display
    display(Passage(bio_markdown()))


def header_markdown(number: int) -> str:
    """Markdown for the first cell of notebook ``number``: its title and its place in the series."""
    title = next(t for n, t, _ in POSTS if n == number)
    return f"# {title}\n\n**Jumps in financial time series, post {number} of {len(POSTS)}**"


def series_markdown(number: int, built: set[str] | None = None) -> str:
    """Markdown for the cell under the bio of notebook ``number``: the pitch and the table of posts.

    ``built`` is the set of notebook stems that exist, so only those are linked.
    """
    rows = []
    for n, t, stem in POSTS:
        if n == number:
            rows.append(f"| **{n}** | **{t}** |")
        elif stem and (built is None or stem in built):
            rows.append(f"| {n} | [{t}]({stem}.ipynb) |")
        else:
            rows.append(f"| {n} | {t} |")
    return "\n".join([
        PITCH,
        "",
        "| # | Post |",
        "|:-:|------|",
        *rows,
    ])


def footer_markdown() -> str:
    """Closing line shared by every notebook."""
    return (
        "---\n\n"
        f"*Code, data loaders and figures: [github.com/PascalLemieux/jumps]({GITHUB}). "
        f"Comments and corrections welcome on [LinkedIn]({LINKEDIN}).*"
    )


# --------------------------------------------------------------------------
# Text that quotes results
# --------------------------------------------------------------------------

def _inline(text: str) -> str:
    """Bold, italics, code and links of one line of Markdown, as HTML."""
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", text)


def markdown_to_html(text: str) -> str:
    """HTML for the small subset of Markdown the passages use: paragraphs, lists, quotes, emphasis."""
    out = []
    for chunk in re.split(r"\n\s*\n", text.strip()):
        lines = [line.strip() for line in chunk.strip().splitlines()]
        if all(line.startswith(">") for line in lines):
            inner = "\n".join(re.sub(r"^> ?", "", line) for line in lines)
            out.append(f"<blockquote>\n{markdown_to_html(inner)}\n</blockquote>")
            continue
        for tag, pattern in (("ul", r"[-*] +"), ("ol", r"\d+\. +")):
            if all(re.match(pattern, line) for line in lines):
                items = "".join(f"<li>{_inline(re.sub('^' + pattern, '', line))}</li>" for line in lines)
                first = re.match(r"\d+", lines[0])
                start = f' start="{first.group()}"' if tag == "ol" and first and first.group() != "1" else ""
                out.append(f"<{tag}{start}>{items}</{tag}>")
                break
        else:
            out.append(f"<p>{_inline(' '.join(lines))}</p>")
    return "\n".join(out)


class Passage:
    """A piece of text shown as the output of a code cell, readable in any viewer."""

    def __init__(self, text: str):
        self.text = text.strip()

    def _repr_mimebundle_(self, include=None, exclude=None) -> dict:
        return {"text/html": markdown_to_html(self.text), "text/markdown": self.text, "text/plain": self.text}

    def __repr__(self) -> str:
        return self.text


class Text:
    """The passages of a notebook that quote its results.

    They are kept in ``notebooks/text/<stem>.md``, one block under each
    ``## key`` line, with ``{name}`` wherever a number goes. The notebook hands
    over the numbers it has just computed and shows the block:
    ``text.say("key", name=value)``. A field can reach into a table, as in
    ``{error[1h]:.0f}`` for a pandas Series called ``error``. No number is typed
    in a sentence, and a block that asks for one the notebook has not given
    stops the run.
    """

    def __init__(self, stem: str):
        self.path = TEXT / f"{stem}.md"
        parts = re.split(r"(?m)^## +(\w+) *$", self.path.read_text(encoding="utf-8"))
        self.blocks = {key: body.strip() for key, body in zip(parts[1::2], parts[2::2])}
        self.facts: dict = {}
        self.used: set[str] = set()
        self._pending: dict = {}

    def render(self, key: str, **facts) -> str:
        """The block ``key`` with every number filled in. New ``facts`` are kept for later blocks."""
        self.facts.update(facts)
        if key not in self.blocks:
            raise KeyError(f"no block '## {key}' in {self.path.name}")
        try:
            filled = self.blocks[key].format(**self.facts)
        except (KeyError, IndexError) as missing:
            raise KeyError(f"block '{key}' of {self.path.name} needs {missing}, which the notebook has not given") from None
        self.used.add(key)
        return filled

    def say(self, key: str, **facts) -> None:
        """Show the block ``key`` under the current cell."""
        from IPython.display import display
        display(Passage(self.render(key, **facts)))

    def later(self, key: str, note: str = "*Filled in from the tables below once the notebook has run.*") -> None:
        """Reserve the place of a block that needs results computed further down, such as the claim."""
        from IPython.display import display
        self._pending[key] = display(Passage(note), display_id=True)

    def fill(self, key: str, **facts) -> None:
        """Write a block into the place reserved by ``later``."""
        self._pending.pop(key).update(Passage(self.render(key, **facts)))

    def write_post(self, key: str, name: str, **facts) -> None:
        """Write the post draft ``posts/<name>`` from the block ``key`` and report its length.

        The draft opens with a title line and closes, after a rule, with the list
        of images to attach. What sits in between is the post, and it has to fit
        in one LinkedIn post.
        """
        draft = self.render(key, **facts)
        post = draft.split("\n---\n")[0].split("\n", 1)[1].strip()
        if len(post) > LINKEDIN_LIMIT:
            raise ValueError(f"{name}: the post is {len(post):,} characters long, over the limit of {LINKEDIN_LIMIT:,}")
        (POSTS_DIR / name).write_text(draft + "\n", encoding="utf-8")
        print(f"posts/{name} written from the numbers above: {len(post):,} characters, limit {LINKEDIN_LIMIT:,}")

    def unused(self) -> list[str]:
        """Blocks of the text file that the notebook never showed."""
        return sorted(set(self.blocks) - self.used)
