import pandas as pd

# sample data
data = {
    "review": [
        "Great app and fast transfer",
        "Login problem every day",
        "Very slow and crashes often"
    ],
    "rating": [5, 1, 2],
    "date": ["2026-05-12", "2026-05-13", "2026-05-14"],
    "bank": ["CBE", "BOA", "Dashen"],
    "source": ["Google Play", "Google Play", "Google Play"]
}

df = pd.DataFrame(data)

# save csv
df.to_csv("data/raw/cleaned_reviews.csv", index=False)

print("cleaned_reviews.csv created successfully!")