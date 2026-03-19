import sqlite3

def setup_database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    cursor.execute('''
        create table if not exists feedback (
            id integer primary key autoincrement,
            name text not null,
            email text not null,
            rating integer not null,
            comments text not null,
            date_submitted timestamp default current_timestamp
        )
    ''')
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    setup_database()