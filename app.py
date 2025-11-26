import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection
import data_processing
#connection to google doc
conn = st.connection("gsheets", type=GSheetsConnection)


#Title 
st. title("College Football Predictor")
st.write("Select your scenario")

cfb_weeks = data_processing.cfb_data()
team = st.selectbox('Team:', cfb_weeks.teams)

#Set up the mask based on the team selected 
opp_mask = data_processing.data["Team"] == team
opponents = list(set(data_processing.data[opp_mask]["opponent"]))
st.selectbox("Opponent:", sorted(opponents))

#Now allow for the points to be selected 
st.number_input("Points Scored:", 
                min_value = 0, 
                step = 1)
st.number_input("Points Allowed:", 
                min_value = 0, 
                step = 1)