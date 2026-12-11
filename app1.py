import streamlit as st

st.title("Wine Quality")
st.header("featire information about wine quality")
st.subheader("user information")
st.text("We are using streamlit for all model")

name=st.text_input("Enter name")

#st.write("name:",name)

st.info("The  text to display about the model,wine description")
st.success("good prediction")
st.warning("bad prediction")
st.metric("average",350)
st.metric("sum",250)
st.text_input("Enter name:")
st.number_input("Enter age:")
st.slider("hours")
st.selectbox("gender",["male","female"])
st.radio("gender",["male","female"])
st.text_area("Write the text:")
tab1,tab2,tab3=st.tabs(3)
with tab1:
    st.write("This is Tab one")
with tab2:
    st.write("This is Tab two")
with tab3:
    st.write("This is Tab three")