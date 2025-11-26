import pandas as pd
#Importing the 2025 year data 
data = pd.read_csv("CollegeFootballRankings2025.csv")

#Grabbing the team names, and treating it as a set so it's just the unique 
#team names
teams = set(data["Team"])
teams = list(teams)
teams = sorted(teams)