from flask import Flask, request

app = Flask(__name__)

search_words = ["apple", "banana", "dragonfruit", "mango"]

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
    matches = [item for item in search_words if query in item.lower()] if query else[]

    results_html = "".join(f"<li>{item}</li>" for item in matches)
    return f"""
    <p>Results for: <strong>{query}</strong></p>
    <ul>{results_html or "<li>No matches found.</li>"}</ul>
    <a href="/">Back to search</a>
    """

if __name__ == "__main__":
    app.run(debug=True)




