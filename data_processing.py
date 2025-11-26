import pandas as pd
#Importing the 2025 year data 
data = pd.read_csv("CollegeFootballRankings2025.csv")

#Grabbing the team names, and treating it as a set so it's just the unique 
#team names
teams = set(data["Team"])
teams = list(teams)
teams = sorted(teams)

class cfb_data(object): 
    #Reading in the data
    def __init__(self):
        self.data = pd.read_csv("CollegeFootballRankings2025.csv")
        teams = set(self.data["Team"])
        teams = list(teams)
        self.teams = sorted(teams)
    def get_pred_data(self, 
                      team, 
                      opponent, 
                    points_scored, 
                    points_allowed):

        #Calculate the point differential 
        point_differential = points_scored - points_allowed
        #set up the win_loss variable based on the point differential  
        if point_differential > 0: 
            win_loss = 1
        else : 
            win_loss = 0

        #Filter down to the specific team 
        team_mask = self.data["Team"] == team
        team_data = self.data[team_mask]

        #Get whether or not it was a home game 
        home_game = sum(team_data[team_data["opponent"] == opponent]["home_game"])

        #Determine if the team is in an SEC Big Ten or ACC conference 
        team_conf = team_data[team_data["opponent"] == opponent]["CONF"] 
        good_conf = team_conf.isin(["Big Ten", "ACC", "SEC"]).iloc[0]
        good_conf = good_conf.astype(int)

        #Determine if the opponent is in the SEC, Big Ten or ACC conference 
        opp_mask = self.data["Team"].str.startswith(opponent)
        opp_conf = self.data[opp_mask]["CONF"].iloc[0]
        if opp_conf in ["Big Ten", "ACC", "SEC"]:
            opp_good_conf = 1
        else: 
            opp_good_conf = 0

        return(home_game, 
        win_loss, 
        good_conf, 
        opp_good_conf,
        point_differential)


    