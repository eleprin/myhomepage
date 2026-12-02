import sqlite3

connection = sqlite3.connect('blog.db')
cursor = connection.cursor()

cursor.execute("""
               create table if not exists blogs (
               id integer primary key, date text, title text, body text
               )
               """
               )

cursor.execute("""
               insert into blogs (date, title, body) values (?, ?, ?)
               """,
               ("2026-11-12 Thursday", "Hiya!", "this is an sqlite test")
               )

connection.commit()
connection.close()
