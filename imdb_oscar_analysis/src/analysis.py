def oscar_stats(df):
    return df.groupby("won_oscar")["metacritic_score"].agg(["mean", "median"])