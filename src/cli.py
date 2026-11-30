
import csv
from pathlib import Path

from src import services
from src.validators import (
    get_required_text,
    get_positive_id,
    get_optional_date
)


# ==============================
# VIEW FUNCTIONS
# ==============================

def show_courses():
    courses = services.get_courses()

    print("\n--- COURSES ---")

    if not courses:
        print("No courses found.")
        return

    for course_id, name in courses:
        print(f"{course_id}. {name}")


def show_topics():
    topics = services.get_topics()

    print("\n--- TOPICS ---")

    if not topics:
        print("No topics found.")
        return

    for topic_id, name, course in topics:
        print(f"{topic_id}. {name} | Course: {course}")


def show_tasks():
    tasks = services.get_tasks()

    print("\n--- TASKS ---")

    if not tasks:
        print("No tasks found.")
        return

    for task_id, title, status, due_date, topic, course in tasks:
        print(
            f"{task_id}. {title} | {status} | "
            f"Due: {due_date or 'Not set'} | "
            f"Topic: {topic} | Course: {course}"
        )


# ==============================
# ADD FUNCTIONS
# ==============================

def add_new_course():
    print("\n--- ADD COURSE ---")

    name = get_required_text("Course name: ")
    description = input("Description: ").strip() or None
    start_date = get_optional_date(
        "Start date (YYYY-MM-DD, optional): "
    )

    course_id = services.add_course(
        name, description, start_date
    )

    print(f"Course added successfully! ID: {course_id}")


def add_new_topic():
    print("\n--- ADD TOPIC ---")
    show_courses()

    course_id = get_positive_id("Enter course ID: ")
    name = get_required_text("Topic name: ")
    description = input("Description: ").strip() or None

    topic_id = services.add_topic(
        course_id, name, description
    )

    print(f"Topic added successfully! ID: {topic_id}")


def add_new_task():
    print("\n--- ADD TASK ---")
    show_topics()

    topic_id = get_positive_id("Enter topic ID: ")
    title = get_required_text("Task title: ")
    due_date = get_optional_date(
        "Due date (YYYY-MM-DD, optional): "
    )

    task_id = services.add_task(
        topic_id, title, due_date
    )

    print(f"Task added successfully! ID: {task_id}")


# ==============================
# UPDATE AND DELETE FUNCTIONS
# ==============================

def change_task_status():
    show_tasks()

    task_id = get_positive_id("\nEnter task ID: ")

    print("\n1. Pending")
    print("2. In Progress")
    print("3. Completed")

    choice = input("Choose new status: ").strip()

    statuses = {
        "1": "Pending",
        "2": "In Progress",
        "3": "Completed"
    }

    if choice not in statuses:
        print("Invalid status choice.")
        return

    updated = services.update_task_status(
        task_id, statuses[choice]
    )

    if updated:
        print("Task status updated successfully.")
    else:
        print("Task ID not found.")


def remove_task():
    show_tasks()

    task_id = get_positive_id(
        "\nEnter task ID to delete: "
    )

    confirm = input(
        "Are you sure? (y/n): "
    ).strip().lower()

    if confirm == "y":
        deleted = services.delete_task(task_id)

        if deleted:
            print("Task deleted successfully.")
        else:
            print("Task ID not found.")
    else:
        print("Deletion cancelled.")


# ==============================
# DASHBOARD
# ==============================

def show_dashboard():
    total, completed, in_progress, pending = (
        services.get_dashboard()
    )

    percentage = (
        completed / total * 100
        if total else 0
    )

    print("\n========== LEARNTRACK DASHBOARD ==========")
    print(f"Total tasks:       {total}")
    print(f"Completed:         {completed}")
    print(f"In Progress:       {in_progress}")
    print(f"Pending:           {pending}")
    print(f"Completion:        {percentage:.2f}%")
    print("==========================================")


# ==============================
# SEARCH FUNCTION
# ==============================

def search_tasks_menu():
    keyword = input(
        "\nEnter search keyword: "
    ).strip()

    if not keyword:
        print("Please enter a search keyword.")
        return

    results = services.search_tasks(keyword)

    print("\n--- SEARCH RESULTS ---")

    if not results:
        print("No matching tasks found.")
        return

    for task_id, title, status, due_date, topic, course in results:
        print(
            f"{task_id}. {title} | {status} | "
            f"Due: {due_date or 'Not set'} | "
            f"Topic: {topic} | Course: {course}"
        )


# ==============================
# CSV EXPORT FUNCTION
# ==============================

def export_tasks_csv():
    tasks = services.get_tasks()

    if not tasks:
        print("No tasks available to export.")
        return

    report_folder = Path("reports")
    report_folder.mkdir(exist_ok=True)

    file_path = report_folder / "learntrack_tasks.csv"

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Task ID",
            "Task Title",
            "Status",
            "Due Date",
            "Topic",
            "Course"
        ])

        writer.writerows(tasks)

    print(f"\nReport exported successfully: {file_path}")


# ==============================
# MAIN MENU
# ==============================

def main_menu():

    actions = {
        "1": add_new_course,
        "2": show_courses,
        "3": add_new_topic,
        "4": show_topics,
        "5": add_new_task,
        "6": show_tasks,
        "7": change_task_status,
        "8": remove_task,
        "9": show_dashboard,
        "10": search_tasks_menu,
        "11": export_tasks_csv
    }

    while True:
        print("\n========== LEARNTRACK ==========")
        print("     Personal Learning Manager")
        print("================================")
        print("1.  Add Course")
        print("2.  View Courses")
        print("3.  Add Topic")
        print("4.  View Topics")
        print("5.  Add Task")
        print("6.  View Tasks")
        print("7.  Update Task Status")
        print("8.  Delete Task")
        print("9.  View Dashboard")
        print("10. Search Tasks")
        print("11. Export Tasks to CSV")
        print("0.  Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("\nThank you for using LearnTrack!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()

            except ValueError:
                print("Invalid input. Please check your entry.")

            except Exception as error:
                print(f"An error occurred: {error}")

        else:
            print("Invalid choice. Please try again.")
