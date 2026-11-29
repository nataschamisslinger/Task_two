#Die Searchengine geht durch den von Index.py erhaltenen Index durch und sucht nach
#Einträgen, welche alle ausgewählten Suchbegriffe enthalten. Danach werden die TF-IDF Werte
#addiert und sortiert. 



def search(search_words, index):
    if not search_words:
        return []

    for word in search_words:
        if word not in index:
            return []

    matching_pages = set(index[search_words[0]])

    for word in search_words[1:]:
        matching_pages &= set(index[word])

        scores = {}

    for page in matching_pages:
        scores[page] = 0

        for word in search_words:
            scores[page] += index[word][page]

    ranked_pages = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    return ranked_pages

if __name__ == "__main__":
    test_index = {
        "python": {"A": 0.3, "B": 0.1},
        "programming": {"A": 0.2, "B": 0.4, "C": 0.5}
    }

    print(search(["python", "programming"], test_index))