import streamlit as st
import json
import os

st.set_page_config(
    page_title="To-Do List",
    page_icon="📝",
    layout="centered"
)

FILE_NAME = "tasks.json"


# Load Tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save Tasks
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


tasks = load_tasks()

st.title("📝 To-Do List App")

st.write("Manage your daily tasks easily.")

st.divider()

# Add Task
new_task = st.text_input("Enter a new task")

if st.button("➕ Add Task"):
    if new_task.strip():
        tasks.append({
            "task": new_task,
            "completed": False
        })
        save_tasks(tasks)
        st.success("Task Added Successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task.")

st.divider()

st.subheader("📋 Your Tasks")

if len(tasks) == 0:
    st.info("No tasks available.")
else:

    for i, task in enumerate(tasks):

        col1, col2 = st.columns([5,1])

        with col1:
            completed = st.checkbox(
                task["task"],
                value=task["completed"],
                key=f"task_{i}"
            )

            if completed != task["completed"]:
                tasks[i]["completed"] = completed
                save_tasks(tasks)

        with col2:
            if st.button("❌", key=f"delete_{i}"):
                tasks.pop(i)
                save_tasks(tasks)
                st.rerun()

st.divider()

completed_tasks = sum(task["completed"] for task in tasks)

st.metric("✅ Completed Tasks", completed_tasks)
st.metric("📌 Total Tasks", len(tasks))

if st.button("🗑 Clear All Tasks"):
    tasks = []
    save_tasks(tasks)
    st.success("All tasks cleared!")
    st.rerun()

st.markdown("---")
st.caption("Made with ❤️ using Streamlit")