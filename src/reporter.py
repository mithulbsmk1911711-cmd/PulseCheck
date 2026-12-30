
import sqlite3


def generate_report():

    connection = sqlite3.connect("data/pulsecheck.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(success),
            COUNT(*) - SUM(success),
            AVG(response_time)
        FROM checks
    """)

    total, successful, failed, average = cursor.fetchone()

    print("\n========== RELIABILITY REPORT ==========")

    if total == 0:
        print("No monitoring records found.")
        connection.close()
        return

    success_rate = (successful / total) * 100

    print("Total Checks:", total)
    print("Successful:", successful)
    print("Failed:", failed)
    print("Success Rate:", round(success_rate, 2), "%")
    print("Average Response Time:", round(average, 3), "seconds")

    print("\n========== API-WISE REPORT ==========")

    cursor.execute("""
        SELECT
            name,
            COUNT(*),
            SUM(success),
            AVG(response_time)
        FROM checks
        GROUP BY name
    """)

    results = cursor.fetchall()

    for row in results:
        name, total, successful, average = row

        print("\nAPI:", name)
        print("Total Checks:", total)
        print("Successful:", successful)
        print("Average Response:", round(average, 3), "seconds")

    connection.close()
