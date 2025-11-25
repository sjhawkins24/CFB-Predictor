import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection
#connection to google doc
conn = st.connection("gsheets", type=GSheetsConnection)


teams = ["test", "test2"]
#Title 
st. title("College Football Predictor")
st.write("Select your scenario")

st.selectbox('Team:', teams)
st.selectbox("Opponent:", teams)
st.number_input("Points Scored:", 
                min_value = 0, 
                step = 1)
st.number_input("Points Allowed:")