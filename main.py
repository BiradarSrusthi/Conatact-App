import requests
import streamlit as st
import pandas as pd

# this is called page configuration
st.set_page_config(
    page_title = "Contact App Project",
    # take this icon on contact emoji from google
    page_icon = "📞"         
)

st.title("Contact App")
st.write("Click on the button below to fresh the user data")

if st.button("Fetch Contacts"):
    # print("Button Clicked")
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()

    users_data = []
    for user in users:
        users_data.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "website": user["website"]
        })

    df = pd.DataFrame(users_data)

    st.subheader("Contact Information")
    st.dataframe(df)






# response = requests.get("https://jsonplaceholder.typicode.com/users")
# users = response.json()

# print(type(users))

# for user in users:
#     print(user["id"])
#     print(user["name"])
#     print(user["email"])
#     print("---------------")


# streamlit run .\main