def extract_package(href: str) -> str:
    return href.split("id=")[-1] if href and "id=" in href else ""


def extract_apps(card, with_rank=False):
    apps = []
    links = card.find_all('a', href=lambda h: h and '/store/apps/details?id=' in h)

    for a in links:
        app = {
            "PACKAGE_NAME": extract_package(a.get("href")),
            "title": None
        }

        title_el = a.find('span', class_='DdYX5')
        if title_el:
            app["title"] = title_el.get_text(strip=True)

        if with_rank:
            rank_el = a.select_one("div[aria-label]")
            app["rank"] = (
                rank_el.get_text(strip=True) if rank_el else None
            )

        apps.append(app)

    return apps
