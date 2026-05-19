import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:1234@localhost:5432/bank_reviews"
)

df = pd.read_csv("data/raw/sentiment_reviews.csv")

df = df.rename(columns={
    "review": "review_text",
    "date": "review_date"
})

bank_mapping = {
    "CBE": 1,
    "BOA": 2,
    "Dashen": 3
}

df["bank_id"] = df["bank"].map(bank_mapping)

# Add identified_theme if missing
if "identified_theme" not in df.columns:
    df["identified_theme"] = "General"

# Keep only required columns
df = df[
    [
        "bank_id",
        "review_text",
        "rating",
        "review_date",
        "sentiment_label",
        "sentiment_score",
        "identified_theme",
        "source"
    ]
]

print(df.head())

# Insert into PostgreSQL
df.to_sql("reviews", engine, if_exists="append", index=False)

print("Data inserted successfully!")