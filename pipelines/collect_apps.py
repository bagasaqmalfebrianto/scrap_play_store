import pandas as pd

from scrapers.top_free_scraper import scrape_top_free
from scrapers.search_scraper import scrape_search
from scrapers.similar_scraper import scrape_similar
from utils.url_builder import build_search_url


def full_scrape_pipeline(
    top_free_url: str,
    keywords: list
) -> pd.DataFrame:

    seen_packages = set()
    final_df = pd.DataFrame()

  
    #  TOP FREE

    print("Scraping TOP FREE...")
    df_top = scrape_top_free(top_free_url)
    df_top = df_top.drop_duplicates("PACKAGE_NAME")

    seen_packages.update(df_top["PACKAGE_NAME"])
    final_df = pd.concat([final_df, df_top], ignore_index=True)

   
    # SEARCH (KEYWORDS)
   
    print("Scraping SEARCH by keywords...")
    for kw in keywords:
        print(f"   - Keyword: {kw}")
        url = build_search_url(kw)
        print(f"Scrap URL : {url}")
        df_search = scrape_search(url)

        df_search = df_search[
            ~df_search["PACKAGE_NAME"].isin(seen_packages)
        ]

        print(f"New apps found: {len(df_search)}")

        seen_packages.update(df_search["PACKAGE_NAME"])
        final_df = pd.concat([final_df, df_search], ignore_index=True)

   
    # SIMILAR (FROM TOP FREE TITLE)
   
    print("Scraping SIMILAR apps from TOP FREE titles...")
    for title in df_top["title"].dropna().unique():
        url = build_search_url(title)
        df_similar = scrape_similar(url)

        df_similar = df_similar[
            ~df_similar["PACKAGE_NAME"].isin(seen_packages)
        ]

        if not df_similar.empty:
            print(f"   - Similar found for [{title}]")

        seen_packages.update(df_similar["PACKAGE_NAME"])
        final_df = pd.concat([final_df, df_similar], ignore_index=True)

    print("Pipeline completed")
    return final_df.reset_index(drop=True)
