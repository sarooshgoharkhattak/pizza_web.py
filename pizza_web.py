import streamlit as st

st.set_page_config(page_title="Pizza Order App", page_icon="🍕")

st.title("🍕 Welcome to Python Pizza Deliveries!")
st.write("---")

size = st.radio("📏 Choose pizza size:", ["Small (S)", "Medium (M)", "Large (L)"])
pepperoni = st.checkbox("🌶️ Add Pepperoni?")
extra_cheese = st.checkbox("🧀 Add Extra Cheese?")

bill = 0

if size =="S":
    bill += 15
elif size =="M":
    bill += 20
elif  size =="L":
    bill += 25
else:
    print("Please enter a valid size.")    

if pepperoni =="y":
    if size == "S":
     bill += 2

else :
    bill += 3

if extra_cheese == "y":
    bill += 1    

print(f"your final bill is :${bill}")

input("\nPress Enter to exit...")



