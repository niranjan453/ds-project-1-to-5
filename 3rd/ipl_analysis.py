import pandas as pd

# Load dataset
df = pd.read_csv("matches.csv")

# Show first 5 rows
print("\n----- First 5 Rows -----")
print(df.head())

# Dataset information
print("\n----- Dataset Info -----")
print(df.info())

# Statistical summary
print("\n----- Dataset Description -----")
print(df.describe())

# Total matches played each season
print("\n----- Matches Per Season -----")

matches_per_season = df['season'].value_counts().sort_index()

print(matches_per_season)

# Team with most wins
print("\n----- Team With Most Wins -----")

most_wins = df['winner'].value_counts()

print(most_wins.head(1))

# Matches played at a specific venue
venue_name = "Wankhede Stadium"

print(f"\n----- Matches Played at {venue_name} -----")

venue_matches = df[df['venue'] == venue_name]

print(venue_matches[['season', 'team1', 'team2', 'winner']])

# Top 5 Player of the Match winners
print("\n----- Top 5 Player of the Match Winners -----")

top_players = df['player_of_match'].value_counts().head(5)

print(top_players)

# Check null values
print("\n----- Null Values -----")

print(df.isnull().sum())

# Drop rows with missing values
cleaned_df = df.dropna()

print("\nOriginal Shape:", df.shape)
print("Cleaned Shape:", cleaned_df.shape)

# Select specific columns
print("\n----- Selected Columns -----")

print(df[['team1', 'team2', 'winner']].head())

# Filter matches won by Mumbai Indians
print("\n----- Mumbai Indians Wins -----")

mi_wins = df[df['winner'] == 'Mumbai Indians']

print(mi_wins[['season', 'team1', 'team2', 'winner']].head())

# Groupby example
print("\n----- Wins Per Season -----")

wins_per_season = df.groupby('season')['winner'].count()

print(wins_per_season)

# Sort values example
print("\n----- Highest Margin Wins -----")

high_margin = df.sort_values(by='win_by_runs', ascending=False)

print(high_margin[['season', 'winner', 'win_by_runs']].head())