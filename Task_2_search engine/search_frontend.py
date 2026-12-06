from flask import Flask, request
from searchengine import search as whoosh_search
from html import escape

app = Flask(__name__)

search_words = ["student", "banana", "dragonfruit", "mango"]

@app.route("/")
def home():
    return """
    <head>
    <title>OsnaSearch</title>
    </head>
    <body style= "display:flex; flex-direction:column; justify-content: center; align-items: center; height:100vh; margin:0;">
        <img src='https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c5/Peacock_Plumage.jpg/500px-Peacock_Plumage.jpg'>
        <h1 style= "margin:0; font-size=28px;">OsnaSearch</h1>
        <h2>..your search bar of trust!</h2>
        <form action="/search" method="get">
            <input type="text" name="q" placeholder="Search here..." required>
            <button type="submit">GO!</button>
        </form>
    </body>    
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




