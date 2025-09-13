import streamlit as st
import langchain_helper

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox("Pick a Cuisine", ("African", "Chinese", "Thai", "Arabian", "Balinese", "Indian"))

print(cuisine)

if cuisine:
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)
    print(response)
    st.header(response["restaurant_name"])
    menu_items = response["menu_items"].split(",")
    st.write("**Food items**")
    for item in menu_items:
        st.write("-", item)