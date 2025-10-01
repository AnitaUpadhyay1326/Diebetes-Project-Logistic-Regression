import streamlit as st
from gtts import gTTS


st.title("Text-to-Speech Converter")
st.markdown("Convert your text into audio")

text_input=st.text_area("enter your text for conversion :","hello this is a text to speech demo")
accent=st.selectbox("Select your accent:",["en","hi","fr","de"])
if st.button("Convert your text"):
    pass
