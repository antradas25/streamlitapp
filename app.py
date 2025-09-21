import streamlit as st
import pandas as pd
import time
 

st.title("hi my name is antra")
st.header("iimt university")
st.write("object")
st.markdown("""
### my hobbies
-listening music
-reading            
-writting            
""")
 
st.code("""
for i in range(1,11):
        
    print(i * 2)    
        
""")

st.metric("revenue","rs 3l","-3%")
st.sidebar.title("class")
col1,col2=st.columns(2)
with col1:
    st.metric("revenue","rs 3l","3%")
with col2:
    st.metric("revenue","rs 3l","-3%")

st.error("can't access")  

st.success("succesfully")

st.info("this is my first website")

st.warning("danger");

bar=st.progress(0)

for i in range(1,101):
    # time.sleep(0.1)
    bar.progress(i)


email = st.text_input("enter your email")
age = st.number_input("enter age")
date = st.date_input("enter date")
password=st.text_input("enter password")
button=st.button("login")
gender=st.selectbox("select gender",["male","female","others"])


if button:
    if email== "dasantra0020@gmail.com" and password=="1234":
        st.success("successfully login")
    else:
        st.error("login failed")   


# st.image("D:\Antra Das\Downloads\Blue Flat Illustrative Human Artificial Intelligence Technology Logo (1).png")

# # st.video("D:\Antra Das\Videos\mobilevideos\VID-20240413-WA0096.mp4")

# df = pd.read_csv(r"C:\Users\Antra\Downloads\titanic_train.csv")

# st.dataframe(df)