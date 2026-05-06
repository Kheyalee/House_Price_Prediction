import streamlit as st
import pandas as pd

st.set_page_config(page_icon='🤖',page_title='My First Streamlit App',layout='wide')

st.title('My First Streamlit App')
st.header('Header')
st.subheader('Subheader')
st.text('This is the very first app that we are building.')

# To run the file -> streamlit run app.py

#Display-------------------------------------------------------------------------------
a=1000
#a
st.write(a)
df=pd.read_csv('E:\Streamlit\Student_Performance.csv')
df

#widgets-> components of the web application------------------------------------------------------------------
#input widgets
tab1,tab2,tab3=st.tabs(['Input Widets','Other Widgets','Columns'])
with tab1:
    st.subheader('Input Widgets')
    st.text_input('Name: ',placeholder="Enter your name")
    pwd=st.text_input("Password: ",placeholder='Enter the password',type='password')
    content=st.text_area('Address: ',placeholder='Enter your address')
    num=st.number_input('Age: ',min_value=1,max_value=100)
    #slider
    st.slider('Select: ',min_value=1,max_value=100,value=30)# you can use arrow 
    #keys to move the slider
with tab2:
    st.selectbox('Select Country',options=['None','India','US','Pakistan','China','Japan'])
    gender=st.radio('Select Gender',options=['Male','Female','Other'],horizontal=True)
    page=st.pills('Menu: ',options=['Page 1','Page 2','Page 3'],selection_mode='multi')
    if page=='Page 1':
        st.write('You have selected ',page)
    elif page=='Page 2':
        st.write('You have selected ',page)
    else:
        st.write('You have selected ',page)
    pages=st.segmented_control('Pages: ',options=['🏡Home','⚙️Prediction','🔠About','📞Contact'])
    # Windows+.-> emoji
    if st.button('Click me'):
        st.text('You have clicked this button')
    st.image('E:\Streamlit\orchid.avif',width=200)
    st.file_uploader('Upload',type=['csv','pdf'])
with tab3:
    col1,col2=st.columns([2,1],border=2)
    col3,col4=st.columns([2,2],border=2)
    # col3,col4=st.columns()
    with col1:
        st.text_input('Age: ',placeholder="Enter your name")
        st.text_input('Old: ',placeholder="Enter your name")
        st.text_input('Young: ',placeholder="Enter your name")
    with col2:
        st.slider('Select: ',min_value=1,max_value=100,value=30,key=1)
    with col3:
        st.image('E:\Streamlit\orchid.avif',width=200)
    with col4:
        st.file_uploader('Upload',type='csv')

with st.sidebar:
    st.title('My first app')
    st.logo('E:\Streamlit\orchid.avif')
    st.slider('Age: ')
    
    
    