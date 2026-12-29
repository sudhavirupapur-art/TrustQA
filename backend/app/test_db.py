
from app.database import check_database_connection


def main():
    try:
        database = check_database_connection()
        print(f"Database connected successfully: {database}")
    except Exception as error:
        print(f"Database connection failed: {error}")


if __name__ == "__main__":
    main()
