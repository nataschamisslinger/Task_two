from flask import Flask, request
from searchengine import search as whoosh_search
from html import escape

"""This File contains the actual search surface.
Please run the index.py file first, otherwise you will receive an error note.
"""

app = Flask(__name__)

search_words = ["student", "banana", "dragonfruit", "mango"]

#Startpage with search bar and design elements
@app.route("/")
def home():
    return """
    <head>
    <title>OsnaSearch</title>
    </head>
    <body style= " display:flex; flex-direction:column; justify-content: center; align-items: center; height:100vh; margin:0; background-color:#E3F4FF">
        <img src='https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c5/Peacock_Plumage.jpg/500px-Peacock_Plumage.jpg'>
        <h1 style= "margin:0; color:#000080; font-size:60px;">OsnaSearch</h1>
        <h2>...your search bar of trust!</h2>
        <form action="/search" method="get">
            <input type="text" name="q" placeholder="Search here..." required style="width:320px; height:38px; font-size:28px">
            <button type="submit" style="width:66px; height:38px; font-size:28px" >GO!</button>
        </form>
    </body>    
        """

#input and result page
@app.route("/search")
def search(): 
    
    query = request.args.get("q", "").strip().lower()
    matches = whoosh_search(query) if query else []

    # this block is for the example txt (and rest), fetches txt_snippet from searchengine
    result_items = []
    for item in matches:
        txt_snippet = item.get("txt_snippet", "")
        snippet_html = f"<p>{txt_snippet}</p>" if txt_snippet else ""

        # copied the code that was in results_html before here in result_items, is later handed over
        result_items.append(
        f'<li><a href="{escape(item["url"], quote=True)}">'
        f'{escape(item["title"])}</a> '
        f'(Score: {item["score"]:.3f})'
        f'{snippet_html}</li>'
    )

    results_html = "".join(result_items)

   
    return f"""
    <head>
    <title>OsnaSearch</title>
    </head>
    <body style="background-color:#E3F4FF">
        <form action="/search" method="get">
            <input type="text" name="q" placeholder="New search.." required style="width:320px; height:38px; font-size:28px">
            <button type="submit" style="width:66px; height:38px; font-size:28px" >GO!</button>
        </form>

        <p>Search results for: <strong>{query}</strong></p>
        <ul>{results_html or "<li>No matches found.</li>"}</ul>
        <a href="/">Back to main page</a>
    </body>
    """


if __name__ == "__main__":
    app.run(debug=True)




