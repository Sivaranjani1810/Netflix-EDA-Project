import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

print("=" * 50)
print("NETFLIX EDA PROJECT")
print("=" * 50)

# Basic Information
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------
# Data Cleaning
# -------------------------

df["director"] = df["director"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")

# -------------------------
# Visualization 1
# Movies vs TV Shows
# -------------------------

plt.figure(figsize=(6,4))
sns.countplot(x="type", data=df)
plt.title("Movies vs TV Shows")
plt.savefig("movies_vs_tvshows.png")
plt.show()

# -------------------------
# Visualization 2
# Ratings Distribution
# -------------------------

plt.figure(figsize=(10,5))
sns.countplot(
    y="rating",
    data=df,
    order=df["rating"].value_counts().index
)
plt.title("Content Ratings")
plt.savefig("ratings_distribution.png")
plt.show()

# -------------------------
# Visualization 3
# Top 10 Countries
# -------------------------

top_countries = (
    df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,5))
top_countries.plot(kind="bar")
plt.title("Top 10 Countries Producing Netflix Content")
plt.ylabel("Count")
plt.savefig("top_countries.png")
plt.show()

# -------------------------
# Visualization 4
# Content Added Per Year
# -------------------------

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

df["year_added"] = df["date_added"].dt.year

plt.figure(figsize=(10,5))
df["year_added"].value_counts().sort_index().plot()
plt.title("Netflix Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.savefig("content_per_year.png")
plt.show()

# -------------------------
# Visualization 5
# Top Genres
# -------------------------

genres = (
    df["listed_in"]
    .str.split(", ")
    .explode()
)

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(10,5))
top_genres.plot(kind="bar")
plt.title("Top 10 Genres")
plt.ylabel("Count")
plt.savefig("top_genres.png")
plt.show()

# -------------------------
# Visualization 6
# Release Year Distribution
# -------------------------

plt.figure(figsize=(10,5))
sns.histplot(df["release_year"], bins=30)
plt.title("Release Year Distribution")
plt.savefig("release_year_distribution.png")
plt.show()

# -------------------------
# Key Insights
# -------------------------

print("\n" + "=" * 50)
print("KEY INSIGHTS")
print("=" * 50)

movie_count = len(df[df["type"] == "Movie"])
tv_count = len(df[df["type"] == "TV Show"])

print(f"\nMovies: {movie_count}")
print(f"TV Shows: {tv_count}")

print("\nTop 5 Countries:")
print(top_countries.head())

print("\nTop 5 Genres:")
print(top_genres.head())

print("\nConclusion:")
print("1. Netflix contains more Movies than TV Shows.")
print("2. Content additions increased significantly after 2015.")
print("3. Drama and International content are highly popular.")
print("4. United States contributes the highest amount of content.")
print("5. Netflix expanded rapidly in recent years.")

print("\nEDA Completed Successfully!")