import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
st.title("Temperature and Pressure Changes Throughout the Earth's Atmosphere")
st.write("Use the sliders to navigate your hot air balloon")
# Graph, y-axis is altitude 0 - 60km, x-axis is temp -70 - 30C
altitude = st.slider("Select an altitude 0 - 60km", min_value = 0, max_value = 60, value = 5, step = 1)
if altitude
...


click = st.button("Plot!")
left_column, right_column = st.colmuns(2)
figure, axes = plt.subplots()
axes.set_ylim(0,60)
axes.set_ylabel("Altitude (km)")
if clicked:
