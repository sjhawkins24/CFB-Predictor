import arviz as az 
import numpy as np
#Loading in bayes trace 

class model(object):
    def __init__(self):
        self.trace = az.from_netcdf("cfb_bayes.nc")

    def bayes_pred(self, 
                   home_game, 
                   win_loss, 
                   good_conf, 
                   opp_good_conf, 
                   point_differential): 
        """Function that accepts features and returns prediction from bayesian model"""
        #Transform the inputs inti numpy arrays 
        home_game = np.array([home_game])
        win_loss = np.array([win_loss])
        good_conf = np.array([good_conf])
        opp_good_conf = np.array([opp_good_conf])
        point_differential = np.array([point_differential])
        #Get the lists of the values from the model 
        intecept = self.trace.posterior['intercept'].values.flatten()
        beta = np.array([self.trace.posterior['home_game'].values.flatten(), 
                self.trace.posterior['win_loss'].values.flatten(), 
                self.trace.posterior['good_conf'].values.flatten(), 
                self.trace.posterior['opp_good_conf'].values.flatten(), 
                self.trace.posterior['point_differential'].values.flatten(), 
                self.trace.posterior['home_X_win'].values.flatten(), 
                self.trace.posterior['win_X_opp'].values.flatten(), 
                self.trace.posterior['opp_good_X_good'].values.flatten(), 
                self.trace.posterior['win_X_good'].values.flatten(), 
                self.trace.posterior['win_X_opp_good_X_good'].values.flatten()])
    #beta = pd.DataFrame(beta).T
    #print(beta.shape)

        X = np.array([home_game, 
                    win_loss, 
                    good_conf, 
                    opp_good_conf, 
                    point_differential, 
                    home_game + win_loss,
                    opp_good_conf * win_loss,
                    opp_good_conf * good_conf,
                    good_conf * win_loss,
                    good_conf * opp_good_conf * win_loss])

        #print(beta.shape)
        #print(X.shape)
        res = np.sum(beta * X , axis = 0) + intecept
        #res = sum(res)/len(res)
        return(res)