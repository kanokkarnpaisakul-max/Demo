import streamlit as st
import pandas as pd

# ------------------------
# Mock Data
# ------------------------
customers = pd.DataFrame({
    "CustomerID": ["C001", "C002", "C003"],
    "Name": ["ABC Trading", "XYZ Retail", "LMN Services"],
    "Segment": ["SME PIL", "SME NPL", "SME PIL"],
    "DSCR": [1.2, 0.7, 1.5],
    "ROA": [0.05, -0.02, 0.08],
    "Stage": ["Stage 1", "Stage 3", "Stage 2"]
})

# ------------------------
# Functions
# ------------------------
def ai_recommend(dscr, roa, stage):
    if dscr < 1.0 or stage == "Stage 3":
        return "Restructure Loan", 0.85
    elif roa > 0.05:
        return "Increase Credit Limit", 0.92
    else:
        return "Monitor Closely", 0.75

# ------------------------
# Streamlit App
# ------------------------
st.title("CA Prep (AI Training) Demo")

# Select customer
cust_id = st.selectbox("Select Customer", customers["CustomerID"])
cust = customers[customers["CustomerID"] == cust_id].iloc[0]

st.subheader(f"Customer Profile: {cust['Name']}")
st.write(f"Segment: {cust['Segment']}")
st.write(f"DSCR: {cust['DSCR']}, ROA: {cust['ROA']}, Stage: {cust['Stage']}")

# AI Recommendation
rec, conf = ai_recommend(cust["DSCR"], cust["ROA"], cust["Stage"])
st.subheader("AI Recommendation")
st.success(f"{rec} (Confidence: {conf*100:.0f}%)")

# Editable Memo
st.subheader("RM Memo")
memo = st.text_area("AI Generated Memo", 
    f"Based on financial metrics (DSCR={cust['DSCR']}, ROA={cust['ROA']}), "
    f"the system recommends: {rec}. Confidence: {conf*100:.0f}%.")
st.write("Edited Memo Preview:")
st.info(memo)

# Submit Section
if st.button("Submit for Approval"):
    st.success("Case submitted for approval ✅")


