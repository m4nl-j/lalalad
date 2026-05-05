import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title('First app')
st.write('this is my first app in streamlib')
name = st.text_input('plz enter ur name')
st.write('you entered', name)
age = st.number_input('enter ur age')
st.write('your age is',age)
st.subheader('slide bar')
value=st.slider('please choose from',0,100,50)

st.selectbox('please choose',[1,2,3,4])
data = pd.DataFrame({'A':[1,2,3],'B':[4,5,6]})
st.dataframe(data)
st.sidebar.title('available datasets')
b=st.sidebar.slider('pick a number',1,40,5)
if st.button('plot graph'):
    st.write('Button clicked')

    fig,ax = plt.subplots()
    x=np.linspace(-np.pi,np.pi,100)
    y=np.cos(x)

    ax.plot(x,y)
    st.pyplot(fig)