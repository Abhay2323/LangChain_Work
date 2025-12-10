import streamlit as st
import langchain_helper
st.title("Restaurant Name Generator")
cuisine = st.sidebar.selectbox("Pick a Cuisine",("Indian","Mexican","Italian","Arabic","American","chinese","Thai","Spanish"))


if cuisine:
    response= langchain_helper.generate_restaurant_name_and_items(cuisine)
    #st.write("Raw Response:", response)
    st.header(response["restaurant_name"]["restaurant_name"])
    menu_items = response["Menu_items"].split(",")
    st.write("**Menu Items:**")
    for item in menu_items:
       st.write("-",item)


