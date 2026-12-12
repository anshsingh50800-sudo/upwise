from bs4 import BeautifulSoup

html = open("store.html", encoding="utf-8").read()
# live page: html = requests.get(url, timeout=10).text
soup = BeautifulSoup(html, "html.parser")

print(soup.h1.get_text())
for book in soup.select("div.book:not(.sold-out)"):
    title = book.h2.get_text(strip=True)
    price = int(book.select_one("span.price").text[1:])
    print(f"{book['data-id']}  {title:<14} {price}")
