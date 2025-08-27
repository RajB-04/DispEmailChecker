import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",       # or your MySQL server IP
    user="root",            # your MySQL username
    password="LenovoLOQ@4mysql", # your MySQL password
    database="dispemails"       # your database name
)

# Create a cursor object
cursor = conn.cursor()



# Close connection
# cursor.close()
# conn.close()


# add records from allowlist.conf to the db

with open("allowlist.conf", "r") as file:
    for line in file:
        domain = line.strip()
        if domain:  # Check if the line is not empty
            cursor.execute("SELECT * FROM DispEmailDomains WHERE email_domains = %s", (domain,))
            record = cursor.fetchall()
            if not record:
                cursor.execute("INSERT INTO DispEmailDomains (email_domains) VALUES (%s)", (domain,))
                conn.commit()
                # Commit the transaction

    # Execute a query
    cursor.execute("SELECT email_domains FROM DispEmailDomains")

    # Fetch all rows
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    # close cursor and connection
    cursor.close()
    conn.close()
