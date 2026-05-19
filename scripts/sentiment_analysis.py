import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data/raw/cleaned_reviews.csv")

def get_sentiment(text):
    score = TextBlob(str(text)).sentiment.polarity

    if score > 0:
        label = "positive"
    elif score < 0:
        label = "negative"
    else:
        label = "neutral"

    return label, score

df[['sentiment_label', 'sentiment_score']] = df['review'].apply(
    lambda x: pd.Series(get_sentiment(x))
)

df.to_csv("data/raw/sentiment_reviews.csv", index=False)

print(df[['review', 'sentiment_label', 'sentiment_score']].head())