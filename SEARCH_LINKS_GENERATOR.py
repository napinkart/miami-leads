import webbrowser
import urllib.parse
from datetime import datetime

SEARCH_QUERIES = [
    "property management Miami",
    "Miami rental property management",
    "short term rental management Miami",
    "Airbnb property management Miami",
    "Miami real estate investment company"
]

def generate_google_link(query):
    encoded_query = urllib.parse.quote_plus(query)
    return f"https://www.google.com/search?q={encoded_query}"

html_content = f"""
<html>
<head>
    <title>Prospect Search Links</title>
</head>
<body>
    <h2>Miami Prospect Search Links</h2>
    <p>Generated at: {datetime.now()}</p>
    <ul>
"""

for query in SEARCH_QUERIES:
    link = generate_google_link(query)
    html_content += f'<li><a href="{link}" target="_blank">{query}</a></li>\n'

html_content += """
    </ul>
</body>
</html>
"""

filename = "prospect_search_links.html"

with open(filename, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"✅ File created: {filename}")

# Optional: Automatically open in browser
webbrowser.open(filename)