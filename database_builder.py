import sqlite3


def save_to_database(all_scholarships):

    # Connect to database
    connection = sqlite3.connect("scholarships.db")

    # Create cursor
    cursor = connection.cursor()

    # Create table if it doesn't exist
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scholarships (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        scholarship_name TEXT,
        eligibility_criteria TEXT,
        deadline TEXT,
        award_amount TEXT,
        application_link TEXT
    )
    """)

    # Insert all scholarship records
    for scholarship in all_scholarships:

        cursor.execute("""
        INSERT INTO scholarships (
            scholarship_name,
            eligibility_criteria,
            deadline,
            award_amount,
            application_link
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            scholarship["scholarship_name"],
            scholarship["eligibility_criteria"],
            scholarship["deadline"],
            scholarship["award_amount"],
            scholarship["application_link"]
        ))

    # Save changes
    connection.commit()

    # Verify data
    cursor.execute("SELECT * FROM scholarships")

    rows = cursor.fetchall()

    print("\nDatabase Contents:\n")

    for row in rows:
        print(row)

    # Close database
    connection.close()