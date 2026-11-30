
class Course:
    def __init__(self, course_id, course_name, description=None, start_date=None):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description
        self.start_date = start_date

    def __str__(self):
        return self.course_name


class Topic:
    def __init__(self, topic_id, course_id, topic_name, description=None):
        self.topic_id = topic_id
        self.course_id = course_id
        self.topic_name = topic_name
        self.description = description

    def __str__(self):
        return self.topic_name


class Task:
    def __init__(self, task_id, topic_id, task_title, status="Pending", due_date=None):
        self.task_id = task_id
        self.topic_id = topic_id
        self.task_title = task_title
        self.status = status
        self.due_date = due_date

    def __str__(self):
        return f"{self.task_title} - {self.status}"
