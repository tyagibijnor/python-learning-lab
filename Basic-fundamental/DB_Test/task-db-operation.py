
import psycopg2

# Database configuration
HOST = "localhost"
USER = "postgres"
PASSWORD = "Welcome@124"
PORT = "5432"
DATABASE = "tutudude_assignment"

conn = psycopg2.connect(
    host=HOST,
    user=USER,
    password=PASSWORD,
    port=PORT,
    database=DATABASE
)

conn.autocommit = True
cursor = conn.cursor()

cursor.execute("""
    SELECT 1 FROM pg_database
    WHERE datname = %s
""", ("tutudude_assignment",))
if cursor.fetchone() is None:
    cursor.execute("CREATE DATABASE tutudude_assignment")
    print("Database created successfully!")
else:
    print("Database already exists. Reusing it.")
print("Database created successfully!")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100),
    salary NUMERIC(10,2)
)
""")

conn.commit()
print("Table created successfully!")
cursor.execute("""
INSERT INTO employees (name, city, salary)
VALUES
('Rahul', 'Delhi', 45000),
('Amit', 'Noida', 55000),
('Priya', 'Gurgaon', 60000)
""")

conn.commit()
print("Sample records inserted!")

name = input("Enter employee name: ")
city = input("Enter employee city: ")
salary = float(input("Enter employee salary: "))

cursor.execute(
    """
    INSERT INTO employees (name, city, salary)
    VALUES (%s, %s, %s)
    """,
    (name, city, salary)
)

conn.commit()
print("Employee inserted successfully!")


print("\nAll Employee Records:")

cursor.execute("SELECT * FROM employees")

records = cursor.fetchall()

for row in records:
    print(row)

search_city = input("\nEnter city to search: ")

cursor.execute(
    "SELECT * FROM employees WHERE city = %s",
    (search_city,)
)
records = cursor.fetchall()
print("\nEmployees from", search_city)
for row in records:
    print(row)

choice = input("\nDo you want to delete all records? (yes/no): ")

if choice.lower() == "yes":
    cursor.execute("TRUNCATE TABLE employees RESTART IDENTITY")
    conn.commit()
    print("All employee records deleted!")

cursor.close()
conn.close()
print("\nDatabase connection closed successfully!")


