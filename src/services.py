
from src.db import get_connection


def add_course(name, description, start_date):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO courses (course_name, description, start_date)
                VALUES (%s, %s, %s)
                RETURNING course_id;
                """,
                (name, description, start_date)
            )
            return cur.fetchone()[0]


def get_courses():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT course_id, course_name FROM courses ORDER BY course_id;"
            )
            return cur.fetchall()


def add_topic(course_id, name, description):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO topics (course_id, topic_name, description)
                VALUES (%s, %s, %s)
                RETURNING topic_id;
                """,
                (course_id, name, description)
            )
            return cur.fetchone()[0]


def get_topics():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT t.topic_id, t.topic_name, c.course_name
                FROM topics t
                JOIN courses c ON t.course_id = c.course_id
                ORDER BY t.topic_id;
                """
            )
            return cur.fetchall()


def add_task(topic_id, title, due_date):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO tasks (topic_id, task_title, due_date)
                VALUES (%s, %s, %s)
                RETURNING task_id;
                """,
                (topic_id, title, due_date)
            )
            return cur.fetchone()[0]


def get_tasks():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT tk.task_id, tk.task_title, tk.status,
                       tk.due_date, t.topic_name, c.course_name
                FROM tasks tk
                JOIN topics t ON tk.topic_id = t.topic_id
                JOIN courses c ON t.course_id = c.course_id
                ORDER BY tk.task_id;
                """
            )
            return cur.fetchall()


def update_task_status(task_id, status):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE tasks
                SET status = %s
                WHERE task_id = %s;
                """,
                (status, task_id)
            )
            return cur.rowcount


def delete_task(task_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM tasks WHERE task_id = %s;",
                (task_id,)
            )
            return cur.rowcount


def get_dashboard():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    COUNT(*) AS total,
                    COUNT(*) FILTER (WHERE status = 'Completed') AS completed,
                    COUNT(*) FILTER (WHERE status = 'In Progress') AS in_progress,
                    COUNT(*) FILTER (WHERE status = 'Pending') AS pending
                FROM tasks;
                """
            )
            return cur.fetchone()

def search_tasks(keyword):
    with get_connection() as conn:
        with conn.cursor() as cur:
            search = f"%{keyword}%"

            cur.execute(
                """
                SELECT
                    tk.task_id,
                    tk.task_title,
                    tk.status,
                    tk.due_date,
                    t.topic_name,
                    c.course_name
                FROM tasks tk
                JOIN topics t ON tk.topic_id = t.topic_id
                JOIN courses c ON t.course_id = c.course_id
                WHERE
                    tk.task_title ILIKE %s
                    OR t.topic_name ILIKE %s
                    OR c.course_name ILIKE %s
                    OR tk.status ILIKE %s
                ORDER BY tk.task_id;
                """,
                (search, search, search, search)
            )

            return cur.fetchall()
