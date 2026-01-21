from urllib.parse import quote_plus

def build_search_url(keyword: str) -> str:
    encoded = quote_plus(keyword)
    return (
        f"https://play.google.com/store/search?q={encoded}&c=apps"
    )
