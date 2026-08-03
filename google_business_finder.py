import requests
from datetime import datetime
import os



API_KEY = os.getenv("SERPAPI_KEY")

if not API_KEY:
    raise ValueError("SERPAPI_KEY environment variable not set.")

CATEGORIES = {
    "Property Management": "property management Miami",
    "Rental Property Management": "Miami rental property management",
    "Short Term Rental Management": "short term rental management Miami",
    "Airbnb Management": "Airbnb property management Miami",
    "Real Estate Investment": "Miami real estate investment company"
}

EXCLUDE = [
    "wikipedia",
    "tripadvisor",
    "zillow",
    "realtor",
    "airbnb.com",
    "facebook",
    "linkedin",
    "youtube"
]

def search_google(query):
    url = "https://serpapi.com/search"
    params = {
        "engine": "google",
        "q": query,
        "api_key": API_KEY,
        "num": 10
    }
    response = requests.get(url, params=params)
    return response.json()

html_content = f"""
<html>
<head>
<title>Miami Business Leads</title>
<style>
body {{ font-family: Arial; }}
h2 {{ color: #2c3e50; }}
li {{ margin-bottom: 5px; }}
</style>
</head>
<body>
<h1>Miami Rental Business Prospects</h1>
<p>Updated: {datetime.now()}</p>
"""

for category, query in CATEGORIES.items():
    print(f"Searching: {category}")
    data = search_google(query)

    html_content += f"<h2>{category}</h2><ul>"

    if "organic_results" in data:
        for result in data["organic_results"]:
            link = result.get("link", "")
            title = result.get("title", "")

            if any(bad in link.lower() for bad in EXCLUDE):
                continue

            html_content += f'<li><a href="{link}" target="_blank">{title}</a></li>'

    html_content += "</ul>"

html_content += "</body></html>"

# Write index.html
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("✅ HTML generated.")

# Git auto push
os.system("git add .")
os.system(f'git commit -m "update leads {datetime.now()}"')
os.system("git push")

print("✅ Changes pushed to GitHub.")