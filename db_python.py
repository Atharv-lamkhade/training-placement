import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Connect to MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="EmployeeDB"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        # Insert a new department
        insert_query = """
            INSERT INTO departments
            (DepartmentID, DepartmentName, Location)
            VALUES (%s, %s, %s)
        """

        values = [
            (8 , "social media" , "Mumbai"),
            (9 , "PR","PUNE"),
            (10 ,"NGO","bangalore"),
            (11 ,"Data science","Bangalore")            
        
        ]

        cursor.executemany(insert_query, values)
        connection.commit()

        print("Department inserted successfully!")

        # Display all tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        for table in tables:
            table_name = table[0]

            print("\n", table_name)

            # Display all records from each table
            cursor.execute(f"SELECT * FROM `{table_name}`")

            # Get column names
            columns = [col[0] for col in cursor.description]

            print(" | ".join(columns))
            print("-" * 60)

            # Get all records
            rows = cursor.fetchall()

            for row in rows:
                print(" | ".join(str(value) for value in row))

            if not rows:
                print("No data found!")

except Error as e:
    print(f"Error occurred - {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("\nDatabase Connection Closed!")