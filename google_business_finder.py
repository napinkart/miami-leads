import requests
from datetime import datetime

API_KEY = "93a9165f3300fb65ddcb4c14bd1e7290053287855a0a7affcaee55b6d3bec0a0"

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
</head>
<body>
<h1>Miami Rental Business Prospects</h1>
<p>Generated: {datetime.now()}</p>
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

filename = "miami_google_prospects.html"

with open(filename, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"\n✅ File created: {filename}")