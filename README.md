# Movie-Rating-Analysis-System

##  Project Overview

This project is a Python-based data analysis application that processes, analyzes, and visualizes movie ratings dataset from `MOVIE_RATING.csv`. It uses object-oriented programming to handle data cleaning, extract key statistics, and generate informative visual charts

The project includes:
- Automated Data Loading & Cleaning 
- Outlier Filtering (Ratings bound between 1 and 10) 
- Top-Rated Movie Identification 
- Category-wise Statistical Grouping 
- Data Visualizations (Bar Charts and Histograms )

---

#  Technologies Used

- Python 
- Pandas 
- NumPy 
- Matplotlib 

---

#   Project Structure

The project code is organized into modular classes to enforce clean structure and reusability :
- `DataHandler` — Base class responsible for importing datasets, handling missing entries (`dropna`), and filtering invalid rating boundaries[ .
- `MovieDataAnalyzer` — Inherits from `DataHandler` to calculate general averages, locate the highest-rated movies, and describe summary statistics grouped by genre category .
- `MovieVisualizer` — A dedicated visualization class that generates distributions and category comparison plots using Matplotlib .

---

#   Project Steps

1. **Load Data:** Read raw information directly from `MOVIE_RATING.csv` using specialized handlers .
2. **Clean & Filter:** Drop null records dynamically and keep rows where rating attributes exist realistically between 1 and 10 .
3. **Analyze Trends:** Calculate global average metrics and group records by category to generate standard deviation, count, and quartile reports .
4. **Isolate Top Records:** Sort observations downwardly to instantly isolate the top $n$ highest-performing movies .
5. **Plot Visualizations:** Output visual representations detailing rating distributions and average scores per category across the console runtime .

---

#  Object-Oriented Programming & Data Concepts Used

- **Inheritance:** `MovieDataAnalyzer` derives core loading capabilities directly from the primary `DataHandler` parent class .
- **Data Encapsulation:** Isolates parsing logic, mathematical analysis, and plotting mechanics into clear, separate runtime modules .
- **Data Aggregation:** Leverages Pandas grouping functions (`groupby`) to compute customized subsets of multi-categorical records effortlessly .

---
