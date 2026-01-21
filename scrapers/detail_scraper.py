import time
from google_play_scraper import app


def scrape_details(df):
    field_map = {
        'summary': 'summary',
        'title': 'title',
        'descs': 'description',
        'score': 'score',
        'ratings': 'ratings',
        'reviews': 'reviews',
        'developer': 'developer',
        'released': 'released',
        'updated': 'updated',
        'lastUpdateOn': 'updated'
    }

    for col in field_map:
        df[col] = None

    for i, pkg in enumerate(df["PACKAGE_NAME"]):
        try:
            res = app(pkg, lang='id', country='id')
            for col, key in field_map.items():
                df.at[i, col] = res.get(key)
        except:
            pass
        time.sleep(0.2)

    return df
