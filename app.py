import streamlit as st
import pandas as pd
import joblib
import os
print(os.path.getsize('model/sales_pro (2)'))
print(os.path.getsize('model/sales_pro.pkl'))

st.set_page_config(page_title='sales prediction',page_icon='wide')

model=joblib.load('model/sales_pro (1).pkl','rb')
st.title('sales commerce app')