import streamlit as st
from requests import get
import numpy as np
import pandas as pd
import datetime

st.write('Wat is de volgende waarde van de hourly close price van MSFT?')

response = get('http://127.0.0.1:5000/predict')

timestamp = response.json()['datetime']
prediction = response.json()['target']


st.write(f'# {timestamp}: ${prediction:.2f}')


# streamlit run dashboard.py