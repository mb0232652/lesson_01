from sqlalchemy import create_engine, text
from config import DB_URL

db_connection_string = DB_URL
db = create_engine(db_connection_string)


def test_delete_student():
    connection = db.connect()
    transaction = connection.begin()
    connection.execute(text("INSERT INTO student (user_id, level, "
                            "education_form, "
                            "subject_id) "
                            "VALUES (:user_id, :level, :education_form, "
                            ":subject_id) "),
                       {"user_id": 1003,
                        "level": "Beginner",
                        "education_form": "personal",
                        "subject_id": 1})
    result = connection.execute(
            text("select * from student where user_id = :user_id"),
            {"user_id": 1003}).mappings().all()
    assert len(result) == 1
    assert result[0]["level"] == "Beginner"
    assert result[0]["education_form"] == "personal"
    assert result[0]["subject_id"] == 1

    connection.execute(text("DELETE FROM student WHERE user_id = :user_id"),
                       {"user_id": 1003})
    result = connection.execute(
            text("select * from student where user_id = :user_id"),
            {"user_id": 1003}).mappings().all()

    assert len(result) == 0

    transaction.commit()
    connection.close()
