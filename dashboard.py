# Tweede versie van dashboard.py, nu met een call naar de API in plaats van het model in de dashboard code te hebben.
import re

import streamlit as st
from requests import get
import numpy as np
import pandas as pd
import datetime

st.write('Wat is de volgende waarde van de hourly close price van MSFT?')

# Dit is de call naar de lokale API
#response = get('http://127.0.0.1:5000/predict')

# Dit is de call naar de API op render.com
response = get('https://dsba-api.onrender.com/predict')

print(response.content)

timestamp = response.json()['datetime']
prediction = response.json()['target']


st.write(f'# {timestamp}: ${prediction:.2f}')


# streamlit run dashboard.py