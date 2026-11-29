







pages = crawl("https://www.uni-osnabrueck.de/fb8/en/ikw")

for page in pages.values():
    writer.add_document(**page)

writer.commit()
