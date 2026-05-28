import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# . Class Structure
class DataHandler:
    def __init__(self,file_path):
        self.filepath=file_path
        self.df=None
    def load_data(self):
        self.df=pd.read_csv(self.filepath)
        self.df.dropna(inplace=True)
        self.df = self.df[self.df['Rating'].between(1, 10)]
        return self.df
class MovieDataAnalyzer(DataHandler):
    def  average_movie_rating(self):
       return self.df['Rating'].mean()
    def  top_rated_movies(self,n=5):
         return self.df.sort_values(by='Rating', ascending=False).head(n)
    def  rating_statistics_by_category(self):
        return self.df.groupby('Category')['Rating'].describe()
class MovieVisualizer:
  def __init__(self, df):
    self.df = df
  def plot_avg_rating_per_category(self):
    avg_ratings = self.df.groupby('Category')['Rating'].mean()
    avg_ratings.plot(kind='bar', title='Average Rating per Category')
    plt.show()
  def plot_rating_distribution(self):
    self.df['Rating'].plot(kind='hist', bins=10, title='Rating Distribution')
    plt.show()
analyze = MovieDataAnalyzer('MOVIE_RATING.csv')
df=analyze.load_data()
print("Average Rating:", analyze.average_movie_rating() )
print("Top Movies:\n", analyze.top_rated_movies())
print("Stats by Category:\n", analyze.rating_statistics_by_category())
viz = MovieVisualizer(df)
viz.plot_avg_rating_per_category()
viz.plot_rating_distribution()