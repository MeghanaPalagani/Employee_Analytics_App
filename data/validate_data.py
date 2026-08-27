import pandas as pd
import streamlit as st
import plotly.express as px

# ---------------------------
# Load the CSV
# ---------------------------
df = pd.read_csv("employees.csv")

# ---------------------------
# Shape: (rows, columns)
# ---------------------------
print("DATASET SHAPE")
print(df.shape)

# ---------------------------
# First and Last5 rows
# ---------------------------
print("\nFIRST 5 ROWS")
print(df.head())
print("\nLAST 5 ROWS")
print(df.tail())

# ----------------------------------------------------
# Check column names, data types, missing values and duplicates
# ----------------------------------------------------
print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE EMPLOYEE IDs")
print(df["Employee_ID"].duplicated().sum())

# ---------------------------
# Numeric Statistics
# ---------------------------
print("\nNUMERIC SUMMARY")
print(df.describe())

print("\nIMPORTANT NUMERIC COLUMNS")
print(
    df[
        [
            "Salary",
            "Bonus",
            "Performance_Rating",
            "Satisfaction_Score"
        ]
    ].describe()
)

