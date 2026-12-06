"""Search the saved Whoosh index without crawling again."""
from whoosh import scoring
from whoosh.index import open_dir
from whoosh.query import And, Term

from index import INDEX_DIR


def search(search_text):
    """Return matching pages sorted by descending TF-IDF score."""
    if not search_text.strip():
        return []

    ix = open_dir(str(INDEX_DIR))

    # Use Whoosh's own analyzer, so searches use the same word
    # normalization (including stop words) as the index.
    tokens = [token.text for token in ix.schema["content"].analyzer(search_text)]
    if not tokens:
        return []

    # All indexed query words must occur in a matching page.
    query = And([Term("content", token) for token in dict.fromkeys(tokens)])

    with ix.searcher(weighting=scoring.TF_IDF()) as searcher:
        results = searcher.search(query, limit=None)
        return [
            {
                "url": hit["url"],
                "title": hit["title"],
                "score": hit.score,
            }
            for hit in results
        ]
