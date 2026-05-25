import streamlit as st
st.title("welcome to Luna Closet")
st.write("my first fashion app")
name = st.text_input("Ritika Aggarwal")
style = st.selectbox("choose your style",["Minimal","Party","Traditional"]) 
color = st.selectbox("choose your color",["white", "blue","black","pink"])  
if st.button("submit"):                                                                                                                                                                         
   
  if style =="Minimal":
    st.write("Recommdended: White top + black jeans")
  elif style =="Party":
    st.write("Recommended: white party dress")
  elif style =="Traditional":
    st.write("Recommended: sarree or kurti")