from sqlalchemy import create_engine, text
from config import DB_URL

db_connection_string = DB_URL
db = create_engine(db_connection_string)


def test_update_student():
    connection = db.connect()
    transaction = connection.begin()
    try:
        my_new_user = text("INSERT INTO student (user_id, level,"
                           "education_form, subject_id)"
                           "VALUES (:user_id, :level, "
                           ":education_form, :subject_id)")
        connection.execute(my_new_user, {"user_id": 1002,
                                         "level": "Beginner",
                                         "education_form": "personal",
                                         "subject_id": 1})
        result = connection.execute(
            text("select * from student where user_id = :user_id"),
            {"user_id": 1002}).mappings().all()

# проверка, что запись есть
        assert len(result) == 1
        assert result[0]["level"] == "Beginner"
        assert result[0]["education_form"] == "personal"
        assert result[0]["subject_id"] == 1

# задать обновление
        sql = text("UPDATE student SET education_form= :new_from WHERE "
                   "user_id= :user_id")
        connection.execute(sql, {"new_from": 'group', "user_id": 1002})

# проверка,что запись обновилась
        result = connection.execute(
            text("select * from student where user_id = :user_id"),
            {"user_id": 1002}).mappings().all()

        assert len(result) == 1
        assert result[0]["education_form"] == "group"
        transaction.commit()

    finally:
        connection.close()
        delete_student(1002)


def delete_student(user_id):
    connection = db.connect()
    transaction = connection.begin()
    connection.execute(text("DELETE FROM student WHERE user_id= :user_id"),
                       {"user_id": user_id})
    transaction.commit()
    connection.close()
