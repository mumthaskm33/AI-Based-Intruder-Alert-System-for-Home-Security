import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change if different
        password="fapss@2023",  # 🔴 put your MySQL password
        database="face_security"
    )

def insert_intruder(date, time, image_path):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO intruders (date, time, image_path, status)
        VALUES (%s, %s, %s, %s)
    """
    values = (date, time, image_path, "UNAUTHORIZED")

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()
def insert_authorized_user(name, embedding_path, face_image_path):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO authorized_users (name, embedding_path, face_image_path, registered_at)
        VALUES (%s, %s, %s, NOW())
    """
    cursor.execute(sql, (name, embedding_path, face_image_path))
    conn.commit()

    cursor.close()
    conn.close()

def get_intruders():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM intruders ORDER BY id DESC")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def get_authorized_users():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM authorized_users ORDER BY id DESC")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def clear_intruders():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM intruders")
    conn.commit()
    cursor.close()
    conn.close()

def get_authorized_user_by_id(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM authorized_users WHERE id = %s", (user_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def delete_authorized_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM authorized_users WHERE id = %s", (user_id,))
    conn.commit()
    cursor.close()
    conn.close()
