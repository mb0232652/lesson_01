from sqlalchemy import create_engine, text

db_connection_string = "postgresql://postgres:123456@localhost:5432/QA144"
db = create_engine(db_connection_string)


def test_insert_student():
    connection = db.connect()
    transaction = connection.begin()
    my_new_user = text("INSERT INTO student (user_id, level, education_form,"
                       "subject_id)"
                       "VALUES (:user_id, :level,"
                       ":education_form, :subject_id)")
    connection.execute(my_new_user, {"user_id": 1001,
                                     "level": "Beginner",
                                     "education_form": "personal",
                                     "subject_id": 1})
    result = connection.execute(
        text("select * from student where user_id = :user_id"),
        {"user_id": 1001}).mappings().all()

    assert len(result) == 1
    assert result[0]["level"] == "Beginner"
    assert result[0]["education_form"] == "personal"
    assert result[0]["subject_id"] == 1

    transaction.commit()
    connection.close()

    delete_student(1001)


def delete_student(user_id):
    connection = db.connect()
    transaction = connection.begin()
    connection.execute(text("DELETE FROM student WHERE user_id = :user_id"),
                       {"user_id": user_id})
    transaction.commit()
    connection.close()
