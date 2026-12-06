"""Build and reuse a Whoosh index for one fixed website."""
from pathlib import Path

from whoosh.fields import ID, STORED, TEXT, Schema
from whoosh.index import create_in, exists_in

from crawler import crawl

# Change this URL to the website your team wants to search.
ROOT_URL = "https://www.uni-osnabrueck.de/fb8/en/ikw"
MAX_PAGES = 20  # crawler.py currently treats iteration_depth as a page limit
INDEX_DIR = Path(__file__).resolve().parent / "indexdir"

SCHEMA = Schema(
    url=ID(stored=True),
    title=TEXT(stored=True),
    content=TEXT,  # searchable, but full text not stored twice
    word_counts=STORED,
    total_word_count=STORED,
)


def build_index(force=False):
    """Build the index once; reuse it for later searches."""
    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    if exists_in(str(INDEX_DIR)) and not force:
        print("Existing index found; skipping crawling.")
        return str(INDEX_DIR)

    pages = crawl(ROOT_URL, iteration_depth=MAX_PAGES)
    if not pages:
        raise RuntimeError("The crawler did not return any pages.")

    # create_in replaces the old index when force=True.
    ix = create_in(str(INDEX_DIR), SCHEMA)
    writer = ix.writer()
    for page in pages.values():
        writer.add_document(**page)
    writer.commit()

    print(f"Indexed {ix.doc_count()} pages from {ROOT_URL}")
    return str(INDEX_DIR)


if __name__ == "__main__":
    build_index()
