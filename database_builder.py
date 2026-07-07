import sqlite3


def save_to_database(all_scholarships):


    connection = sqlite3.connect("scholarships.db")

    cursor = connection.cursor()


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

   
    cursor.execute("DELETE FROM scholarships")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='scholarships'")

    
    for scholarship in all_scholarships:

        scholarship_name = scholarship.get("scholarship_name")

       
        if not scholarship_name or not str(scholarship_name).strip():
            continue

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
            scholarship.get("scholarship_name"),
            scholarship.get("eligibility_criteria"),
            scholarship.get("deadline"),
            scholarship.get("award_amount"),
            scholarship.get("application_link")
        ))

    
    connection.commit()

    
    cursor.execute("SELECT * FROM scholarships")

    rows = cursor.fetchall()

    print("\nDatabase Contents:\n")

    for row in rows:
        print(row)

    
    connection.close()