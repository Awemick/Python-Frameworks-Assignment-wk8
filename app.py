import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

# Set page config
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

# Title and description
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers from the CORD-19 dataset")

@st.cache_data
def load_data():
    # Load a sample of the data since the full dataset is large
    df = pd.read_csv('metadata.csv', nrows=50000)  # Sample first 50k rows
    return df

df = load_data()

# Part 1: Data Loading and Basic Exploration
st.header("1. Data Overview")
st.write(f"Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
st.write("Data types:")
st.dataframe(df.dtypes.to_frame().T)

st.write("First few rows:")
st.dataframe(df.head())

st.write("Missing values:")
missing = df.isnull().sum()
st.dataframe(missing.to_frame().T)

# Part 2: Data Cleaning and Preparation
st.header("2. Data Cleaning")

# Handle missing values
df_clean = df.copy()
# Drop rows with missing titles or abstracts if needed, but for now keep
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
df_clean['year'] = df_clean['publish_time'].dt.year

# Fill missing abstracts with empty string
df_clean['abstract'] = df_clean['abstract'].fillna('')

# Abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(x.split()) if x else 0)

st.write("Cleaned data shape:", df_clean.shape)
st.write("Years range:", df_clean['year'].min(), "to", df_clean['year'].max())

# Part 3: Data Analysis and Visualization
st.header("3. Data Analysis and Visualizations")

# Publications by year
year_counts = df_clean['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
ax1.bar(year_counts.index, year_counts.values)
ax1.set_title('Publications by Year')
ax1.set_xlabel('Year')
ax1.set_ylabel('Number of Papers')
st.pyplot(fig1)

# Top journals
top_journals = df_clean['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
top_journals.plot(kind='bar', ax=ax2)
ax2.set_title('Top 10 Publishing Journals')
ax2.set_xlabel('Journal')
ax2.set_ylabel('Number of Papers')
plt.xticks(rotation=45, ha='right')
st.pyplot(fig2)

# Word cloud for titles
titles_text = ' '.join(df_clean['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(titles_text)
fig3, ax3 = plt.subplots()
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
ax3.set_title('Word Cloud of Paper Titles')
st.pyplot(fig3)

# Distribution by source
source_counts = df_clean['source_x'].value_counts()
fig4, ax4 = plt.subplots()
source_counts.plot(kind='pie', ax=ax4, autopct='%1.1f%%')
ax4.set_title('Distribution by Source')
ax4.set_ylabel('')
st.pyplot(fig4)

# Part 4: Interactive Elements
st.header("4. Interactive Exploration")

# Year range slider
min_year = int(df_clean['year'].min())
max_year = int(df_clean['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

filtered_df = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]
st.write(f"Papers in selected range: {len(filtered_df)}")

# Show sample data
st.subheader("Sample Papers")
st.dataframe(filtered_df[['title', 'authors', 'journal', 'year']].head(10))

# Most frequent words in abstracts
st.subheader("Most Frequent Words in Abstracts")
abstracts_text = ' '.join(filtered_df['abstract'])
words = re.findall(r'\b\w+\b', abstracts_text.lower())
word_counts = Counter(words)
common_words = word_counts.most_common(20)
st.bar_chart(pd.DataFrame(common_words, columns=['Word', 'Count']).set_index('Word'))

# Part 5: Documentation
st.header("5. Summary and Findings")
st.write("""
This app provides a basic exploration of the CORD-19 dataset.

Key findings:
- Most papers are from 2020-2021
- Top journals include various medical and scientific publications
- Common words in titles and abstracts relate to COVID-19 research

Challenges: Handling large dataset, missing values in abstracts and dates.
""")