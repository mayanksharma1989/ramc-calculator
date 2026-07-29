import streamlit as st
import swisseph as swe
st.set_page_config(page_title="RAMC Calculator")
st.title("Swiss Ephemeris RAMC Calculator")
def parse_timezone(tz):
   sign = -1 if tz.startswith("-") else 1
   tz = tz.replace("+", "").replace("-", "")
   h, m = map(int, tz.split(":"))
   return sign * (h + m / 60)
col1, col2, col3 = st.columns(3)
with col1:
   year = st.number_input("Year", value=2026)
with col2:
   month = st.number_input("Month", value=1)
with col3:
   day = st.number_input("Day", value=1)
col1, col2, col3 = st.columns(3)
with col1:
   hour = st.number_input("Hour", value=12)
with col2:
   minute = st.number_input("Minute", value=0)
with col3:
   second = st.number_input("Second", value=0.0)
timezone = st.text_input("Time Zone", "+5:30")
st.subheader("Longitude")
col1, col2, col3, col4 = st.columns(4)
with col1:
   lon_deg = st.number_input("Degrees", value=72)
with col2:
   lon_min = st.number_input("Minutes", value=30)
with col3:
   lon_sec = st.number_input("Seconds", value=0.0)
with col4:
   lon_dir = st.selectbox("Direction", ["E", "W"])
if st.button("Calculate RAMC"):
   tz = parse_timezone(timezone)
   longitude = lon_deg + lon_min/60 + lon_sec/3600
   if lon_dir == "W":
       longitude *= -1
   ut = hour + minute/60 + second/3600 - tz
   jd = swe.julday(year, month, day, ut)
   latitude = 0.0
   cusps, ascmc = swe.houses(jd, latitude, longitude)
   ramc = ascmc[2]
   sidereal = ramc / 15
   h = int(sidereal)
   m = int((sidereal - h) * 60)
   s = (((sidereal - h) * 60) - m) * 60
   st.success("Calculation Complete")
   st.metric("RAMC", f"{ramc:.8f}°")
   st.metric(
       "Sidereal Time",
       f"{h:02d}:{m:02d}:{s:05.2f}"
   )