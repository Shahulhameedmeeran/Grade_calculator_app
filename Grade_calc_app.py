import streamlit as st

st.set_page_config(page_title="Student Grade Manager", layout="centered")


def get_grade(mark: int) -> str:
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


if "students" not in st.session_state:
    st.session_state.students = []

st.title("Student Grade Manager")

with st.form("add_student_form", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, value=0, step=1)
    submitted = st.form_submit_button("Add")

if submitted:
    clean_name = name.strip()
    if not clean_name:
        st.error("Please enter a valid student name.")
    elif not (0 <= mark <= 100):
        st.error("Mark must be between 0 and 100.")
    else:
        st.session_state.students.append(
            {
                "Name": clean_name,
                "Mark": int(mark),
                "Grade": get_grade(int(mark)),
            }
        )
        st.success(f"Added {clean_name}.")

if st.session_state.students:
    st.subheader("Results")
    st.table(st.session_state.students)

    marks = [entry["Mark"] for entry in st.session_state.students]
    average_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    col1, col2, col3 = st.columns(3)
    col1.metric("Average", f"{average_mark:.1f}")
    col2.metric("Highest", highest_mark)
    col3.metric("Lowest", lowest_mark)
else:
    st.info("No students added yet. Use the form above to add the first record.")
    