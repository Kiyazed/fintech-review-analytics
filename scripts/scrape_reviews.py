from google_play_scraper import reviews_all
import pandas as pd

apps = {
    "CBE": "com.combanketh.mobilebanking",
    "BOA": "com.boa.boaMobileBanking",
    "Dashen": "com.dashen.dashensuperapp"
}

all_reviews = []

for bank, app_id in apps.items():
    reviews = reviews_all(
        app_id,
        lang='en',
        country='et'
    )

    for review in reviews:
        all_reviews.append({
            "review": review['content'],
            "rating": review['score'],
            "date": review['at'],
            "bank": bank,
            "source": "Google Play"
        })

df = pd.DataFrame(all_reviews)

df.to_csv("data/raw/bank_reviews.csv", index=False)

print(df.head())
print("Total reviews:", len(df))