import sqlite3
import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('project_path', help='supply the path to the project')
args = parser.parse_args()

path = args.project_path

if not path:
    print('project path is needed', file=sys.stderr)
    sys.exit(1)

connection = sqlite3.connect('./db/projects.db')
cursor = connection.cursor()

cursor.execute( """
                create table if not exists projects (
                id integer primary key, title text, description text, link text, completion_date text
               )
                """
               )
cursor.execute( """
                insert)
                """)



connection.commit()
connection.close()
