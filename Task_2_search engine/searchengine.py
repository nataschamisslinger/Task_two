
from whoosh import scoring
from whoosh.index import open_dir
from whoosh.query import And, Or, Term
from index import INDEX_DIR

"""This File contains the search-algorithm.
Search the saved Whoosh index without crawling again. 
Return matching pages sorted by descending TF-IDF score."""

def search(search_text):
    if not search_text.strip():
        return []

    ix = open_dir(str(INDEX_DIR))

    # Using Whoosh's own analyzer (from content-field) 
    # normalization (like removing stop words) as the index.
    tokens = [token.text for token in ix.schema["content"].analyzer(search_text)] # Takes the analyzer from the content-Field das was declared as "TEXT"
    if not tokens:
        return []

    # All indexed query words must occur in a matching page, the Or allows both title and content but boosts the title
    query = And([
    Or([
        Term("title", token, boost=2.0), 
        Term("content", token),
    ])
    for token in dict.fromkeys(tokens)
])
    # defines the displayed results, hit.highlight() is important for the txt-displaying 
    with ix.searcher(weighting=scoring.TF_IDF()) as searcher:
        results = searcher.search(query, limit=None)
        return [
            {
                "url": hit["url"],
                "title": hit["title"],
                "score": hit.score,
                "txt_snippet" : hit.highlights("content", top=1)
            }
            for hit in results
        ]
    
