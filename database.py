import mysql.connector
from mysql.connector import Error

def get_db_connection():
    """Establishes connection to the MySQL server (localhost)."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''  # Default XAMPP password is empty
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def setup_database():
    """Creates the database and necessary tables if they don't exist."""
    connection = get_db_connection()
    if connection:
        try:
            cursor = connection.cursor()
            
            # Create Database
            cursor.execute("CREATE DATABASE IF NOT EXISTS nibs_group_project")
            cursor.execute("USE nibs_group_project")
            
            # Create group_members table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS group_members (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    member_name VARCHAR(100) NOT NULL,
                    registration_number VARCHAR(50) NOT NULL,
                    course_role VARCHAR(100) NOT NULL
                )
            """)
            
            # Create main_records table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS main_records (
                    record_id INT AUTO_INCREMENT PRIMARY KEY,
                    student_name VARCHAR(100) NOT NULL,
                    admission_number VARCHAR(50) NOT NULL,
                    course VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL
                )
            """)
            
            connection.commit()
            print("Database and tables setup successfully.")
        except Error as e:
            print(f"Error setting up database: {e}")
        finally:
            cursor.close()
            connection.close()

def get_nibs_connection():
    """Returns a connection specifically to the nibs_group_project database."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='nibs_group_project'
        )
        return connection
    except Error as e:
        print(f"Error connecting to nibs_group_project: {e}")
        return None

if __name__ == "__main__":
    setup_database()
