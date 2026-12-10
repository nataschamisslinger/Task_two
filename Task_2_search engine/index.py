"""Build and reuse a Whoosh index for one fixed website."""
from pathlib import Path
from whoosh.fields import ID, STORED, TEXT, Schema
from whoosh.index import create_in, exists_in
from crawler import crawl

""" This File creates a new  index in your local indexdir every time it is runned.
Caution: indexdir must be created beforehand (README.md)."""


ROOT_URL = "https://www.uni-osnabrueck.de/fb8/en/ikw"
MAX_PAGES = 50  # crawler.py currently treats iteration_depth as a page limit
INDEX_DIR = Path(__file__).resolve().parent / "indexdir" # find the path to indexdir on your computer

# whoosh schema: (pls do NOT change content stored again!)
SCHEMA = Schema(
    url=ID(stored=True),
    title=TEXT(stored=True),
    content=TEXT(stored=True),  
    word_counts=STORED,
    total_word_count=STORED,
)

# I changed the force-part bc it results in issues (left it here for clarification -natascha)
def build_index():
    #"""Rebuild an existing index or create one with force=True."""
    #if not force: # important that index can be initialized if not 
        #if not INDEX_DIR.is_dir() or not exists_in(str(INDEX_DIR)): #indexdir must already exist
            #raise FileNotFoundError("indexdir not found, please create an index first. You could use: mkdir -p indexdir")
        #print("Existing index found.")

    pages = crawl(ROOT_URL, iteration_depth=MAX_PAGES) # crawl the root url
    if not pages:
        raise RuntimeError("The crawler did not return any pages.") # if no pages found, return an error

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    ix = create_in(str(INDEX_DIR), SCHEMA) # the index is overwirtten and done again with every call
    writer = ix.writer() #initialize a writer
    for page in pages.values():
        writer.add_document(**page) #add to index
    writer.commit() # commit to index
    print(f"Indexed {ix.doc_count()} pages from {ROOT_URL}")
    return str(INDEX_DIR)



if __name__ == "__main__":
    build_index()
