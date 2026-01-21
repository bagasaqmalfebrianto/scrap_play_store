from pipelines.collect_apps import full_scrape_pipeline
from scrapers.detail_scraper import scrape_details


TOP_FREE_URL = "https://play.google.com/store/apps/category/FINANCE?hl=id"

KEYWORDS = [
    "pinjaman",
    "pinjol",
    "pinjaman online",
    "kredit online",
    "e-wallet",
    "wallet",
    "e-commerce"
]

print("START PLAYSTORE SCRAPING")

df_apps = full_scrape_pipeline(
    top_free_url=TOP_FREE_URL,
    keywords=KEYWORDS
)
print(f"Total Apps Top Free : {len(df_apps)}")

print(f"Total unique apps collected: {len(df_apps)}")

print("Scraping app details...")
df_apps = scrape_details(df_apps)

df_apps.to_csv("data/final_apps.csv", index=False)

print("DONE! Saved to data/processed/final_apps.csv")
