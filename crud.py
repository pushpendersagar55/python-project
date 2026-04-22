import streamlit as st
import mysql.connector
import pandas as pd

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Admin",  # <-- apna password
        database="students_db"
    )

def add_student(name, age, marks):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO student (name, age, marks) VALUES (%s, %s, %s)",
        (name, age, marks)
    )

    conn.commit()
    conn.close()

def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student")
    data = cursor.fetchall()

    conn.close()
    return data

def update_student(id, name, age, marks):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE student SET name=%s, age=%s, marks=%s WHERE student_id=%s",
        (name, age, marks, id)
    )

    conn.commit()
    conn.close()

def delete_student(id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM student WHERE Student_id=%s", (id,))

    conn.commit()
    conn.close()

st.title("Student CRUD App")

menu = st.sidebar.selectbox("Menu", ["Create", "Read", "Update", "Delete"])

if menu == "Create":
    st.subheader("Add Student")

    name = st.text_input("Name")
    age = st.number_input("Age", 1, 100)
    marks = st.number_input("Marks", 0, 100)

    if st.button("Add"):
        add_student(name, age, marks)
        st.success("Student Added")

elif menu == "Read":
    st.subheader("View Student")

    data = view_students()
    df = pd.DataFrame(data, columns=["ID", "Name", "Marks", "Age"])
    st.dataframe(df)

elif menu == "Update":
    st.subheader("Update Student")

    id = st.number_input("Enter ID", 1)
    name = st.text_input("New Name")
    age = st.number_input("New Age", 1, 100)
    marks = st.number_input("New Marks", 0, 100)

    if st.button("Update"):
        update_student(id, name, age, marks)
        st.success("Updated Successfully")

elif menu == "Delete":
    st.subheader("Delete Student")

    id = st.number_input("Enter ID to Delete", 1)

    if st.button("Delete"):
        delete_student(id)
        st.success("Deleted Successfully")