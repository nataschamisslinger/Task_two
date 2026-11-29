from whoosh.index import create_in
from whoosh.fields import *
from crawler import crawl

# Here, the structure of index entires is defined. You can add more fields with metadata, computed values etc.,
# and use them for searching and ranking. 
# We only use a title and a text. (now also url)
#
# The "stored" attribute is used for all parts that we want to be able to fully retrieve from the index
#
schema = Schema(
    url=ID(stored=True),
    title=TEXT(stored=True),
    content=TEXT,
    word_counts=STORED,
    total_word_count=STORED
)

# IMPORTANT: create directory first!
#cd "Task_2_search engine"
#mkdir -p indexdir
#python index.py


# Create an index in the directory indexdr (the directory must already exist!)
ix = create_in("indexdir", schema) #directory must be created beforehand
writer = ix.writer()

pages = crawl("https://www.uni-osnabrueck.de/fb8/en/ikw") #default setting is 5 iterations, can be set with crawl("url", iterations)

for page in pages.values():
    writer.add_document(**page)

writer.commit()

#test
print("Pages in Index:", ix.doc_count())

# Retrieving data --> part of the search algo
#from whoosh.qparser import QueryParser
#with ix.searcher() as searcher:
    # find entries with the words 'first' AND 'last'
    #query = QueryParser("content", ix.schema).parse("first last")
    #results = searcher.search(query)

    # print all results
    #for r in results:
        #print(r)
        


