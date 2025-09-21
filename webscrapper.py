import requests
from bs4 import BeautifulSoup

# Step 1: Choose a news website (example: BBC News)
url = "https://www.bbc.com/news"

# Step 2: Fetch the HTML content
response = requests.get(url)
html_content = response.text

# Step 3: Parse with BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser")

# Step 4: Extract headlines (BBC uses <h2> tags for headlines)
headlines = soup.find_all("h2")

# Step 5: Clean and store headlines in a list
news_list = []
for h in headlines:
    text = h.get_text().strip()
    if text:   # Avoid empty strings
        news_list.append(text)

# Step 6: Save to a .txt file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for i, headline in enumerate(news_list, start=1):
        file.write(f"{i}. {headline}\n")

print("✅ Headlines scraped and saved to headlines.txt")
