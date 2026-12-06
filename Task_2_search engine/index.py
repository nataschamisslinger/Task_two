from whoosh.index import create_in
from whoosh.fields import *
from crawler import crawl

# Here, the structure of index entires is defined. You can add more fields with metadata, computed values etc.,
# and use them for searching and ranking. 
# We only use a title and a text. (now also url)
#
# The "stored" attribute is used for all parts that we want to be able to fully retrieve from the index
#

input = # input Searchbar

if input is None:
    key_url = "https://www.uni-osnabrueck.de/fb8/en/ikw"
else:
    key_url = str(input)


schema = Schema(
    url=ID(stored=True),
    title=TEXT(stored=True),
    content=TEXT (stored=True),
    word_counts=STORED,
    total_word_count=STORED
)

# IMPORTANT: create directory first!
#cd "Task_2_search engine"
#mkdir -p indexdir
#python index.py

ix = create_in("indexdir", schema) #directory must be created beforehand, see above
writer = ix.writer() #initialize writer

def write_ix(key_url):

    pages = crawl(key_url, 50) #default setting is 5 iterations, can be set with crawl("url", iterations)

    # pages is the resulting dictionary from the function crawl()
    for page in pages.values():
        writer.add_document(**page)

    writer.commit() # commit to index (I guess)

    #test
    print("Pages in Index:", ix.doc_count())

if key_url not in ix:
    write_ix(key_url)














# Retrieving data --> part of the search algo
#from whoosh.qparser import QueryParser
#with ix.searcher() as searcher:
    # find entries with the words 'first' AND 'last'
    #query = QueryParser("content", ix.schema).parse("first last")
    #results = searcher.search(query)

    # print all results
    #for r in results:
        #print(r)
        


