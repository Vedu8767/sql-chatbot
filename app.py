import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, inspect
import sqlparse

# -------------------------------
# Database Connection
# -------------------------------
engine = create_engine("sqlite:///company.db")

# -------------------------------
# Schema Reader
# -------------------------------
def get_schema():
    inspector = inspect(engine)
    schema = {}
    for table in inspector.get_table_names():
        schema[table] = [col["name"] for col in inspector.get_columns(table)]
    return schema

# -------------------------------
# SIMPLE NL → SQL LOGIC
# -------------------------------
def nl_to_sql(question):
    q = question.lower()

    if "all employees" in q:
        return "SELECT * FROM employees;"

    if "salary greater than" in q:
        value = "".join(filter(str.isdigit, q))
        return f"SELECT * FROM employees WHERE salary > {value};"

    if "it department" in q:
        return "SELECT * FROM employees WHERE department = 'IT';"

    if "highest salary" in q:
        return "SELECT department, MAX(salary) AS highest_salary FROM employees;"

    if "average salary" in q:
        return "SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department;"

    return None

# -------------------------------
# SQL Safety Check
# -------------------------------
def is_safe_sql(sql):
    parsed = sqlparse.parse(sql)
    forbidden = ["INSERT", "UPDATE", "DELETE", "DROP", "ALTER"]
    for token in parsed[0].tokens:
        if token.value.upper() in forbidden:
            return False
    return True

# -------------------------------
# Execute SQL
# -------------------------------
def execute_sql(sql):
    return pd.read_sql_query(sql, engine)

# -------------------------------
# UI
# -------------------------------
st.set_page_config(page_title="SQL Chatbot", layout="centered")
st.title("🧠 SQL Chatbot (Database-Driven)")
st.write("This chatbot answers questions using live SQL queries.")

question = st.text_input("Ask a question")

if question:
    sql_query = nl_to_sql(question)

    if not sql_query:
        st.error("Sorry, I cannot understand this question yet.")
    else:
        st.subheader("Generated SQL")
        st.code(sql_query, language="sql")

        if is_safe_sql(sql_query):
            result = execute_sql(sql_query)
            st.subheader("Result")
            st.dataframe(result)
        else:
            st.error("Unsafe SQL detected.")
