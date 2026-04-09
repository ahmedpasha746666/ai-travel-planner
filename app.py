import streamlit as st
from src.core.planner import TravelPlanner
from dotenv import load_dotenv


st.set_page_config("Travel Planner App")
st.title("Travel Planner App")
st.write("Plan your perfect day trip with our travel planner app! Just enter your destination and interests, and we'll create a personalized itinerary for you.")

load_dotenv()

with st.form("travel_planner_form"):
    city=st.text_input("Enter your destination city:")
    interests=st.text_input("Enter your interests (comma separated):")
    submit=st.form_submit_button("Plan my trip")

    if submit:
        if city and interests:
            planner=TravelPlanner()
            planner.set_city(city)
            planner.set_interest(interests)
            itineary=planner.create_itineary()
            st.subheader("Your Personalized Itinerary:")
            st.markdown(itineary)
        else:
            st.error("Please enter both city and interests to plan your trip.")