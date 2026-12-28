# used streamlit create dashbord GUI app
import streamlit as st
import pandas as pd
import statistics 
import plotly.express as px

# create a dataset
data={
    "name":["bhavika","dhruv","kalpit","smith","bahvesh","sukesh"],
    "qty":[25,35,5,15,9,12],
    "price":[2500,35500,15500,8500,12800,14850],
    "added_date":["12-12-2026","09-12-2026","03-12-2026","01-12-2026","05-12-2026","19-12-2026"] 
}
df=pd.DataFrame(data)

# final revenue
result=df["price"].sum()
print(result)
# create a web apps dashbord
st.title("angle one analysis app👀🧑‍💻")
st.write("best app that provide 100 percentage excet result😎")
st.success("✅ angle one app created successfully!!")

# add kpi card
col1,col2,col3,col4=st.columns(4)
with col1:
    st.metric(
        label="sum of price",
        value=f"{result}"
    )
with col2:
    st.metric(
        label="max price",
        value=f"{df["price"].max()}"
    )
with col3:
    st.metric(
        label="average price",
        value=f"{df["price"].mean()}"
    )
with col4:
    st.metric(
        label="total user",
        value=f"{df["name"].count()}"
    )
   
st.header("angle one app🧑‍💻🧑‍💻👀")
st.metric(
    label="total revenue in ruppes",
    # value=df["price"].sum(),  or
    value=f" ₹{result}",
    delta="10"
)


# total revenue and all calculation
# crete to find max sale
print("max sale price is:",df["price"].max())
print("min sale price is:",df["price"].min())
print("total sum price is:",df["price"].sum())
print("average sale price is:",df["price"].mean())
print("median sale price is:",statistics.median(df["price"]))
print("mode sale price is:",statistics.mode(df["price"]))
print("standard deviation sale price is:",statistics.stdev(df["price"]))

# display in app
st.divider()
st.header("final statitcs calculations")
st.subheader("final business report!!")
st.write(f"total revenue:{df["price"].sum()}")
st.write(f"total average of revenue: ₹{df["price"].sum()}")
st.write(f"Total users : {df["name"].count()}")

# add devider
st.divider()
st.header("tabular layout")
st.table(df)

# visualized data
st.divider()
st.header("visualize data")
view_chart=px.pie(
    df,
    names="name",
    values="price",
    hole=0.4,
    title="salary-wise data visualized"
)

st.plotly_chart(view_chart, use_container_width=True)