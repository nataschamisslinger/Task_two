import re
from collections import Counter

import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin
#test, teeeest

def crawl(root, iteration_depth=5) -> dict:
    agenda = [root] # what to crawl next
    pages_seen = {root} #set, bc every element only once and search effective
    results = {} # that will be the dictionary the function returns
    original_iterations = iteration_depth # store the arg for the print later
    
    while agenda and iteration_depth > 0: #crawler skeleton, while agenda not empty and iteration_depth not 0
        
        url = agenda.pop() #take url from agenda
        iteration_depth -= 1


        try:
            r = requests.get(
            url,
            headers={"User-Agent": "AIWebPageCheck/1.0"},
            timeout=15,
            )

        except requests.RequestException as e:
            print(f"Error while crawling {url}: {e}")
            continue

        # Check the status code and skip if not 200 OK
        print("Get", r.status_code, r.url)
        if r.status_code != 200: # error code, 200 ok
            continue

        # Parse the page and find all links
        soup = BeautifulSoup(r.content, "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else r.url
        main = soup.find("main") or soup.body or soup
        content = main.get_text(" ", strip=True)
        words = re.findall(r"[^\W\d_]+", content.lower()) #findall looks for everything that matches the conditions

        # [^\W\d_] --> everything that is not space, numbers, _ ; r is Regex, + adds up in Regex

        results[r.url] = {
            "url": r.url,
            "title": title,
            "content": content,
            "word_counts": dict(Counter(words)), # creates a word count dict eg: Counter({'sprache': 2, 'wörter': 1}) -> dict of all words
            "total_word_count" : len(words), # woosh has a TF_IDF_scoring, so porb not necassary
        }
        for link in soup.select("a[href]"): #take certain parts out of sth via .select() to access the links

            # Get the absolute URL of the link, and remove any fragment (the part after #)
            target, _ = urldefrag(urljoin(r.url, link["href"])) #remove the fragment-part of a url
            if (target == root or target.startswith(root + "/")):
                if target not in pages_seen:
                    pages_seen.add(target) #stes take add and not append
                    agenda.append(target)
                    print("Found ", target)

    print(f"Iterations: {original_iterations}. Pages crawled and added to index: {len(results)}")
    return results

#test:
#crawl("https://www.uni-osnabrueck.de/fb8/en/ikw")

#all the found links need to ge added to the agenda ONCE
#--> some kind of check necessary --> pages_seen √
