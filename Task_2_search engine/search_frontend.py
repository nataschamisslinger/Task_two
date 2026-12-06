from flask import Flask, request
from searchengine import search as whoosh_search
from html import escape

app = Flask(__name__)

search_words = ["student", "banana", "dragonfruit", "mango"]

@app.route("/")
def home():
    return """
    <form action="/search" method="get">
        <input type="text" name="q" placeholder="Search here..." required>
        <button type="submit">GO!</button>
    </form>
    """

@app.route("/search")
def search(): 
    
    query = request.args.get("q", "").strip().lower()
    matches = whoosh_search(query) if query else []

    results_html = "".join(
    f'<li><a href="{escape(item["url"], quote=True)}">'
    f'{escape(item["title"])}</a> '
    f'(Score: {item["score"]:.3f})</li>'
    for item in matches
    )

    return {"results": matches}

if __name__ == "__main__":
    app.run(debug=True)




