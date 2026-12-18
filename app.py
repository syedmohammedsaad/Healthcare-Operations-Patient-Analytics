import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Healthcare Operations Analytics", page_icon="🏥", layout="wide")
st.title("Healthcare Operations & Patient Analytics")
st.caption("Synthetic demonstration data · 1,200 encounters · Not real patient records or clinical guidance")
@st.cache_data
def load_data():
    df = pd.read_csv("data/healthcare_encounters.csv", parse_dates=["visit_date"])
    return df
df=load_data()
with st.sidebar:
    st.header("Filters")
    departments=st.multiselect("Department", sorted(df.department.unique()), default=sorted(df.department.unique()))
    admissions=st.multiselect("Admission type", sorted(df.admission_type.unique()), default=sorted(df.admission_type.unique()))
    period=st.date_input("Visit date range", value=(df.visit_date.min().date(), df.visit_date.max().date()))
    if len(period)==2:
        start,end=period
    else:
        start,end=df.visit_date.min().date(),df.visit_date.max().date()
f=df[df.department.isin(departments)&df.admission_type.isin(admissions)&df.visit_date.dt.date.between(start,end)].copy()
if f.empty:
    st.warning("No encounters match the selected filters.")
    st.stop()
c1,c2,c3,c4,c5=st.columns(5)
c1.metric("Encounters",f"{len(f):,}")
c2.metric("Avg wait",f"{f.wait_time_minutes.mean():.1f} min")
c3.metric("Avg stay",f"{f.length_of_stay_days.mean():.1f} days")
c4.metric("30-day readmission",f"{f.readmitted_30d.mean()*100:.1f}%")
c5.metric("Bed-use proxy",f"{f.bed_occupied.mean()*100:.1f}%")
left,right=st.columns(2)
with left:
    st.subheader("Encounter volume by department")
    q=f.groupby("department",as_index=False).size().sort_values("size",ascending=False)
    st.plotly_chart(px.bar(q,x="department",y="size",labels={"size":"Encounters","department":"Department"}),use_container_width=True)
    st.subheader("Average waiting time")
    q=f.groupby("department",as_index=False).wait_time_minutes.mean().sort_values("wait_time_minutes",ascending=False)
    st.plotly_chart(px.bar(q,x="department",y="wait_time_minutes",labels={"wait_time_minutes":"Minutes"}),use_container_width=True)
with right:
    st.subheader("Length of stay distribution")
    st.plotly_chart(px.histogram(f,x="length_of_stay_days",nbins=18,labels={"length_of_stay_days":"Days"}),use_container_width=True)
    st.subheader("Encounter outcomes")
    q=f.groupby("outcome",as_index=False).size()
    st.plotly_chart(px.pie(q,names="outcome",values="size",hole=.45),use_container_width=True)
st.subheader("Department performance summary")
summary=f.groupby("department").agg(encounters=("encounter_id","count"),avg_wait_min=("wait_time_minutes","mean"),avg_stay_days=("length_of_stay_days","mean"),readmission_rate=("readmitted_30d","mean"),bed_use_proxy=("bed_occupied","mean")).reset_index()
st.dataframe(summary.style.format({"avg_wait_min":"{:.1f}","avg_stay_days":"{:.1f}","readmission_rate":"{:.1%}","bed_use_proxy":"{:.1%}"}),use_container_width=True)
st.download_button("Download filtered encounters",f.to_csv(index=False).encode("utf-8"),"filtered_healthcare_encounters.csv","text/csv")
