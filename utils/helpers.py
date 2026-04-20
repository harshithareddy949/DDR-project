import pandas as pd

def load_data():
    df = pd.read_csv("3.1-data-sheet-udemy-courses-business-courses.csv")

    df = df[['course_title', 'subject', 'level', 'Rating', 'num_subscribers', 'url']].dropna()

    df["features"] = (
        df["course_title"].str.lower() + " " +
        df["subject"].str.lower() + " " +
        df["level"].str.lower()
    )

    return df