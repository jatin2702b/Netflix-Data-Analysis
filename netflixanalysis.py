import pandas as pd
import matplotlib.pyplot as plt

#load the data
df = pd.read_csv(r'C:\Users\jatin bisht\datascproject\Netflix_Data_Analysis\netflix_titles.csv',encoding = "latin-1")
print(df.head())
print(df.info())

#cleaning data
df = df.dropna(subset = ['type','release_year','rating','country','duration'])
type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index,type_counts.values,color = ['skyblue','orange'])
plt.title('Number of Movies vs TV shows on netflix')
plt.xlabel('Type')
plt.ylabel('Type')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png')
plt.show()

rating_counts = df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts,labels=rating_counts.index,autopct='%1.1f%%',startangle=90)
plt.title("Percentage of content")
plt.tight_layout()
plt.savefig('content_rating_pie.png')
plt.show()

movie_df = df[df['type']=='Movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace('min','').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'],bins =30, color='orange',edgecolor="black")
plt.title('Distribution of movie duration')
plt.xlabel('Duration of movie')
plt.ylabel('no of movies')
plt.tight_layout()
plt.savefig('movie_duration_hist.png')
plt.show()

# Count number of shows per release year
year_counts = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(year_counts.index, year_counts.values, color='skyblue', edgecolor="black", s=80, alpha=0.7)
plt.title('Number of Shows Released per Year')
plt.xlabel('Release Year')
plt.ylabel('Number of Shows')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('shows_per_year_scatter.png')
plt.show()

# Drop missing countries and split multiple countries
country_counts = df['country'].dropna().str.split(',').explode().str.strip()
# Get top 10 countries
top_countries = country_counts.value_counts().head(10)
# Plot horizontal bar graph
plt.figure(figsize=(10,6))
plt.barh(top_countries.index, top_countries.values, color='skyblue')
plt.title('Top 10 Countries by Number of Shows')
plt.xlabel('Number of Shows')
plt.ylabel('Country')
plt.gca().invert_yaxis()  
plt.tight_layout()
plt.savefig('top_countries_hbar.png')
plt.show()

# Group by release_year and type
year_type_counts = df.groupby(['release_year', 'type']).size().unstack(fill_value=0)
plt.figure(figsize=(12,6))
plt.plot(year_type_counts.index, year_type_counts['Movie'], label='Movies', color='orange', marker='o')
plt.plot(year_type_counts.index, year_type_counts['TV Show'], label='TV Shows', color='skyblue', marker='s')
plt.title('Movies vs TV Shows Released Over the Years')
plt.xlabel('Release Year')
plt.ylabel('Number of Releases')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('movies_vs_tvshows_years.png')
plt.show()
