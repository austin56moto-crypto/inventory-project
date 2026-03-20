import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Add Item"])

st.title("Inventory Manager")

if page == "Add Item":
    st.header("Add New Item")
    name = st.text_input("Name")
    price = st.number_input("Price", min_value=0.0)

    if st.button("Add"):
        try:
            res = requests.post(f"{BACKEND_URL}/items", json={"name": name, "price": price})
            if res.status_code == 200:
                st.success("Item added successfully")
            else:
                st.error(res.text)
        except:
            st.error("Backend not reachable")

elif page == "Dashboard":
    st.header("Items List")
    try:
        res = requests.get(f"{BACKEND_URL}/items")
        items = res.json()

        for item in items:
            st.write(f"ID: {item['id']} | {item['name']} - ${item['price']}")

            col1, col2 = st.columns(2)

            with col1:
                if st.button(f"Delete {item['id']}"):
                    requests.delete(f"{BACKEND_URL}/items/{item['id']}")
                    st.rerun()

            with col2:
                new_name = st.text_input(f"Name {item['id']}", item['name'])
                new_price = st.number_input(f"Price {item['id']}", value=item['price'])

                if st.button(f"Update {item['id']}"):
                    requests.put(
                        f"{BACKEND_URL}/items/{item['id']}",
                        json={"name": new_name, "price": new_price}
                    )
                    st.rerun()

    except:
        st.error("Cannot connect to backend")
