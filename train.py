import pandas as pd
from sklearn.preprocessing import LabelEncoder
import pymc as pm
import arviz as az
#Bringing in data
data = pd.read_csv("CleanedTrainingData.csv")

#Keeping just the columns that are of interest to the model 
keep_cols = ["rank_change", "week", "Team", "opponent", "win_loss", "OT", "OT_num", \
             "points_allowed", "points_scored", "point_differential", \
                "home_game", "CONF", "ranked_opponent", "opponent_conf"]
data = data[keep_cols]

#Loading label encoder to handle string columns
le = LabelEncoder()
#Transforming the conference data into numerical values that the models will be able to interperate 
data["SEC"] = le.fit_transform(data["CONF"] == "SEC")
data["BigTen"] = le.fit_transform(data["CONF"] == "Big Ten")
data["ACC"] = le.fit_transform(data["CONF"] == "ACC")
data["good_conf"] = le.fit_transform(data["CONF"].isin(["SEC", "Big Ten", "ACC"]))
data["opp_SEC"] = le.fit_transform(data["opponent_conf"] == "SEC")
data["opp_BigTen"] = le.fit_transform(data["opponent_conf"] == "Big Ten")
data["opp_ACC"] = le.fit_transform(data["opponent_conf"] == "ACC")
data["opp_good_conf"] = le.fit_transform(data["opponent_conf"].isin(["SEC", "Big Ten", "ACC"]))
data["ranked_opponent"] = le.fit_transform(data["ranked_opponent"])

#Creating the interaction variables 
data["home_X_win"] = data["home_game"] * data["win_loss"]
data["win_X_opp_good_X_good"] = data["win_loss"] * data["opp_good_conf"] * data["good_conf"]
data["win_X_opp"] = data["win_loss"] * data["opp_good_conf"] 
data["opp_good_X_good"] = data["opp_good_conf"] * data["good_conf"]
data["win_X_good"] = data["win_loss"] * data["good_conf"] 

#Bayesian model 
with pm.Model() as linear_model:
     
    # Intercept
    intercept = pm.Normal('intercept', mu = 0  , sigma = 5)
    
    # Features 
    #Starting with the single order polynomials 
    home_game = pm.Normal('home_game', mu = 0,
                          sigma = 5)
    win_loss = pm.Normal('win_loss', mu = 0,
                          sigma = 5)
    good_conf = pm.Normal('good_conf', mu = 0,
                           sigma = 5)
    opp_good_conf = pm.Normal("opp_good_conf", mu = 0,
                               sigma = 5)
    point_differential = pm.Normal('point_differential', mu = 0,
                                    sigma = 5)
    
    #Now the second order polynomials 
    home_X_win = pm.Normal('home_X_win', mu = 0,# 2.5409,
                            sigma = 5)#2.800)
    win_X_opp = pm.Normal('win_X_opp', mu = 0, #4.6779,
                           sigma = 5)# 2.695)
    opp_good_X_good = pm.Normal('opp_good_X_good', mu = 0, #4.9273,
                                 sigma = 1)#3.074)
    win_X_good = pm.Normal('win_X_good', mu = 0, #3.1573,
                            sigma = 5)#2.935)
    
    #And last the third degree polynomials 
    win_X_opp_good_X_good = pm.Normal('win_X_opp_good_X_good', mu = 0 , #-8.8019 ,
                                       sigma = 5)#3.946)

    # Standard deviation
    sigma = pm.HalfNormal('sigma', sigma = 5)
    # Expected value for the BLR model
    mu = intercept + (home_game*data['home_game'] + win_loss*data["win_loss"] + good_conf*data["good_conf"] + \
                    opp_good_conf*data["opp_good_conf"] + point_differential*data["point_differential"] + \
                    home_X_win*data["home_X_win"] + win_X_opp*data["win_X_opp"] + opp_good_X_good*data["opp_good_X_good"] + 
                    win_X_good*data["win_X_good"] + win_X_opp_good_X_good*data["win_X_opp_good_X_good"]) 
    
    # Defining the likelihood function
    # Specifies the observed data comes from a normal distribution with mean mu and std sigma.
    y_hat= pm.Normal("y_hat", mu = mu, sigma=sigma, observed=data['rank_change'])
    
    # Generating 10000 samples from the posterior distribution
    trace = pm.sample(10000)  

trace.to_netcdf("cfb_bayes.nc")