# import pakages
import streamlit as st # frontend userinterface design
import numpy as np # it is used for scientific calculation
import pandas as pd # It is used for data analysys

st.title("Hello,streamlit")
st.write(":streamlit: This is your first streamlit app")
st.text("Lets go started")
st.write("My name is Jidnyasa Somankar")

# conditional logic
name = st.text_input("Enter Your Name :")
if st.button("Greet"):
    st.success(f"Hello {name}")
#Displaying data and charts
df = pd.DataFrame(np.random.randn(10, 2), columns=["A" , "B"])
st.line_chart(df)
st.bar_chart(df)

#File uploading and chatching
upload_file = st.file_uploader("Upload File" , type="csv")
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

    # all the userinterface of streamlit
    st.header("this is a header")
    st.subheader("This is a subheader")
    st.markdown("**Bold** , *Italic* ,[Link](https://www.help4code.com/)")
    st.text_area("Write your message")
    st.number_input("pick a number", min_value=0, max_value=100)
    st.slider("choose a range",0,100)
    st.selectbox("Select a fruit",["Apple", "Banana" , "Mango"])
    st.multiselect("choose toppings",["cheese", "tomato","olives"])
    st.radio("Pick one",["Option A", "Option B"])
    st.checkbox("I agree terms and condition")

    # form code
    with st.form("Login Form"):
       username = st.text_input("username")
       password = st.text_input("password", type="password")
       submitted = st.form_submit_button("Login")

       if submitted:
           st.success(f"welcome, {username}")

#
#Check radio button
option = st.radio("Choose View", ["Show chart", "Show table"])
if option =="Show chart":
    st.write("Chart would be appear here")
else:
    st.write("Table would be appear here")

if st.checkbox("Show details"):
    st.info("Here are more details")

    #Media layout and advance widget
    st.sidebar.title("New Chart")
    st.image("https://thehindustangazette.com/wp-content/uploads/2022/01/Smriti-Mandhana.jpg")
    st.video("https://youtu.be/Y2NWEwXQa8o?si=gUPngry8DKv0VzIS")

