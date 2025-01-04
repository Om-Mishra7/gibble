import os
import logging
from dotenv import load_dotenv
import psycopg2
import psycopg2.extras


class Database:
    def __init__(self):
        load_dotenv()
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO)

        try:
            self.connection = self.get_connection(
                os.getenv("DB_NAME"),
                os.getenv("DB_HOST"),
                os.getenv("DB_PASSWORD"),
                os.getenv("DB_PORT"),
                os.getenv("DB_USER"),
            )
        except Exception as e:
            self.logger.error(f"Failed to initialize the database: {e}")
            self.connection = None

    def get_connection(self, db_name, db_host, db_password, db_port, db_user):
        if not all([db_name, db_host, db_password, db_port, db_user]):
            raise ValueError("One or more required environment variables are missing.")
        try:
            connection = psycopg2.connect(
                dbname=db_name,
                user=db_user,
                password=db_password,
                host=db_host,
                port=db_port,
            )
            self.logger.info("Database connection successful.")
            return connection
        except Exception as error:
            self.logger.error(f"Error connecting to the database: {error}")
            raise error

    def ensure_connection(self):
        try:
            self.connection.cursor().execute("SELECT 1")
        except (Exception, psycopg2.OperationalError):
            self.logger.warning("Reconnecting to the database...")
            self.connection = self.get_connection(
                os.getenv("DB_NAME"),
                os.getenv("DB_HOST"),
                os.getenv("DB_PASSWORD"),
                os.getenv("DB_PORT"),
                os.getenv("DB_USER"),
            )


    def fetch_all_words(self):
        self.ensure_connection()
        cursor = self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cursor.execute("SELECT word FROM reverse_index")
        return cursor.fetchall()
    

    def remove_words(self, words):
        self.ensure_connection()
        cursor = self.connection.cursor()
        for word in words:
            cursor.execute("DELETE FROM reverse_index WHERE word = %s", (word["word"],))
        self.connection.commit()
        cursor.close()
        self.logger.info(f"Removed {len(words)} words from the index.")


# class Cleaner:
#     def __init__(self):
#         self.db = Database()
#         self.valid_words = open("valid_words.txt", "r").read().splitlines()
#         self.indexes_to_remove = []

#     def clean(self):
#         indexed_words = self.db.fetch_all_words()

#         for word in indexed_words:
#             if word["word"] not in self.valid_words:
#                 self.indexes_to_remove.append(word)

#         self.db.remove_words(self.indexes_to_remove)
            
            

