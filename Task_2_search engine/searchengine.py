#Die Searchengine geht durch den von Index.py erhaltenen Index durch und sucht nach
#Einträgen, welche alle ausgewählten Suchbegriffe enthalten. Danach werden die TF-IDF Werte
#addiert und sortiert. 

from whoosh.index import open_dir
from whoosh.qparser import QueryParser
from whoosh import scoring


def search(search_words):

    if not search_words:
        return []

    ix = open_dir("indexdir")

    parser = QueryParser("content", ix.schema)
    query_text = " AND ".join(search_words)
    query = parser.parse(query_text)

    with ix.searcher(weighting=scoring.TF_IDF()) as searcher:
        results = searcher.search(query, limit=None)

        ranked_pages = []

        for result in results:
            ranked_pages.append({
                "url": result["url"],
                "title": result["title"],
                "score": result.score
            })

    return ranked_pages