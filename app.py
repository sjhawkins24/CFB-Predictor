import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from streamlit_gsheets import GSheetsConnection
import data_processing
import model
#connection to google doc
conn = st.connection("gsheets", type=GSheetsConnection)
cfb_input = data_processing.cfb_data()
cfb_model = model.model()

#Title 
st. title("College Football Predictor")
st.write("Select your scenario")

team = st.selectbox('Team:', cfb_input.teams)

#Set up the mask based on the team selected 
opp_mask = data_processing.data["Team"] == team
opponents = list(set(data_processing.data[opp_mask]["opponent"]))
opponent = st.selectbox("Opponent:", sorted(opponents))

#Now allow for the points to be selected 
points_scored = st.number_input("Points Scored:", 
                                min_value = 0, 
                                step = 1)
points_allowed = st.number_input("Points Allowed:", 
                                 min_value = 0, 
                                 step = 1)

#Take the inputs and create the variables needed for the model 
home_game, win_loss, good_conf, opp_good_conf, point_differential = cfb_input.get_pred_data(team,
                                                                                  opponent,
                                                                                  points_scored, 
                                                                                  points_allowed)

#Run the variables created above through the prediction function 
pred = cfb_model.bayes_pred(home_game, 
                     win_loss, 
                     good_conf, 
                     opp_good_conf, 
                     point_differential)

#Adding a distribution plot 
fig, ax = plt.subplots(figsize=(8, 6))
sns.histplot(pred, ax = ax)
ax.set_title("Rank Change") 
st.pyplot(fig)
#st.write(pred)