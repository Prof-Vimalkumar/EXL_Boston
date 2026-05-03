#Create a simple linear regression model to predict the median values of the houses
#Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load the dataset
fname = "data//boston.csv"
df = pd.read_csv(fname)
#print(df.head())

#Create IVs and DV
#IVs - CRIM, CHAS, NOX, RM, AGE, DIS
X = df[["CRIM", "CHAS", "NOX", "RM", "AGE", "DIS"]]
#DV - MEDV
y = df["MEDV"]

#Create a linear regression model
from sklearn.linear_model import LinearRegression
linreg = LinearRegression()
lrMod = linreg.fit(X, y)

#Predict the price for first five rows of the dataset
#lrPred = lrMod.predict(X[1:5])
#print(lrPred)

#Let's convert this into a streamlit app
import streamlit as st
import plotly.express as px #pip install plotly
import altair as alt #pip install altair
from plotly import graph_objs as go

st.title("Boston Housing")
st.subheader("Predicting the price of houses in Boston: Using a linear regression model")

st.image("data//boston_house.png")

#create a streamlit sidebar with radio buttons for navigation
nav = st.sidebar.radio("Navigation", ["Home", "Prediction"])

if nav == "Home":
    st.subheader("Home")
    if st.checkbox("Show data in a table format"):
        st.dataframe(df)
    
    if st.checkbox("Show data on a Map"):
        #dispaly the map of Boston
        city_data = df[['LON', 'LAT', 'MEDV']]
        city_data.columns = ['longitude', 'latitude', 'price']
        st.map(city_data, size= 'price' * 10)

if nav == "Prediction":
    st.subheader("Prediction")
    
    #Create a form for user input
    v_name = st.text_input("Enter your name")
    v_dob = st.date_input("Enter your date of birth")
    v_email = st.text_input("Enter your email")

    #IVs - CRIM, CHAS, NOX, RM, AGE, DIS
    v_room = st.number_input("Enter the number of rooms", min_value=1, max_value=10, value=3)
    v_age = st.slider("Enter the age of the house", min_value=0, max_value=100, value=10)
    v_dis = st.slider("Enter the distance to employment centers", min_value=0.0, max_value=25.0, value=5.0, step=0.5)

    on = st.toggle("The property is located near the Charles River")
    if on:
        v_chas = 1
    else:
        v_chas = 0

    v_crim = st.number_input("Enter the per capita crime rate", min_value=0.0, max_value=10.0, value=1.0, step=0.1)
    v_nox = st.number_input("Enter the nitric oxides concentration", min_value=0.0, max_value=1.0, value=0.3, step=0.1)

if st.button("Predict Price"):
    #create a dataframe for the user inputs
    #IVs - CRIM, CHAS, NOX, RM, AGE, DIS   
    input_data = pd.DataFrame([[v_crim, v_chas, v_nox, v_room, v_age, v_dis]], 
                              columns=["CRIM", "CHAS", "NOX", "RM", "AGE", "DIS"])

    #predict the medv
    price = lrMod.predict(input_data)[0] * 1000

    #Display the predicted price
    st.success(f"the predicted price of the house is ${price:,.2f}")