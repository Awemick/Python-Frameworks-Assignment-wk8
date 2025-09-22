# CORD-19 Data Explorer

A Streamlit web application for exploring and analyzing the CORD-19 research dataset, focusing on COVID-19 research papers.

## Overview

This project provides an interactive exploration of COVID-19 research papers from the CORD-19 dataset. It includes data loading, cleaning, analysis, and visualizations to understand patterns in scientific publications related to COVID-19.

## Features

- **Data Overview**: Display dataset structure, data types, and missing values
- **Interactive Filtering**: Filter papers by publication year range
- **Visualizations**:
  - Publications by year (bar chart)
  - Top publishing journals (bar chart)
  - Word cloud of paper titles
  - Distribution by source (pie chart)
  - Most frequent words in abstracts
- **Data Sample**: View filtered paper samples

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/Frameworks_Assignment.git
   cd Frameworks_Assignment
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Ensure `metadata.csv` is in the project directory (download from [Kaggle CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge))

2. (Optional) Run the analysis script to generate visualizations:
   ```bash
   python analysis.py
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

4. Open your browser to the provided URL and explore the data interactively.

## Dataset

The analysis uses the `metadata.csv` file from the CORD-19 dataset, which contains information about COVID-19 research papers including titles, abstracts, publication dates, authors, and journals.

**Note**: For performance, the app loads a sample of 50,000 rows from the full dataset.

## Key Findings

- Most COVID-19 research papers were published in 2020-2021
- Top publishing journals include various medical and scientific publications
- Common themes in titles and abstracts relate to COVID-19, SARS-CoV-2, and clinical research
- Papers come from multiple sources including PMC, bioRxiv, and medRxiv

## Technologies Used

- Python 3.7+
- Streamlit (web application)
- Pandas (data manipulation)
- Matplotlib & Seaborn (visualizations)
- WordCloud (text visualization)

## Project Structure

```
Frameworks_Assignment/
├── analysis.py           # Standalone data analysis script
├── app.py                # Main Streamlit application
├── metadata.csv          # Dataset (not included - download separately)
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── gpt.py                # Alternative implementation (optional)
```

## Learning Outcomes

This project demonstrates:
- Loading and exploring real-world datasets
- Basic data cleaning and preparation techniques
- Creating meaningful visualizations
- Building interactive web applications with Streamlit
- Presenting data insights effectively

## Challenges and Reflections

- Handling large datasets efficiently (implemented sampling)
- Dealing with missing values in abstracts and publication dates
- Converting date formats and extracting temporal features
- Creating responsive visualizations for web display

## License

This project is for educational purposes as part of the Python Frameworks Assignment.