import sqlite3
import pandas as pd


def search_scholarships(keyword):

    connection = sqlite3.connect("scholarships.db")

    query = """
    SELECT *
    FROM scholarships
    WHERE scholarship_name LIKE ?
    OR eligibility_criteria LIKE ?
    """

    df = pd.read_sql_query(
        query,
        connection,
        params=(f"%{keyword}%", f"%{keyword}%")
    )

    connection.close()

    return df