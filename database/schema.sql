
-- LearnTrack Database Schema

-- 1. Courses table
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    course_name VARCHAR(150) NOT NULL,
    description TEXT,
    start_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Topics table
CREATE TABLE IF NOT EXISTS topics (
    topic_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    course_id INTEGER NOT NULL,
    topic_name VARCHAR(150) NOT NULL,
    description TEXT,

    CONSTRAINT fk_topics_course
        FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
        ON DELETE CASCADE
);

-- 3. Tasks table
CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    topic_id INTEGER NOT NULL,
    task_title VARCHAR(200) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Pending',
    due_date DATE,

    CONSTRAINT fk_tasks_topic
        FOREIGN KEY (topic_id)
        REFERENCES topics(topic_id)
        ON DELETE CASCADE,

    CONSTRAINT chk_task_status
        CHECK (status IN ('Pending', 'In Progress', 'Completed'))
);
