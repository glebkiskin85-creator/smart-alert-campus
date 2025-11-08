import sqlite3

DB_PATH = "data/database.db"

def init_db():
    """Создаёт базу данных, если её нет"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            url TEXT,
            result TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_check(user_id, url, result):
    """Сохраняет результат проверки"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO checks (user_id, url, result) VALUES (?, ?, ?)",
                   (user_id, url, result))
    conn.commit()
    conn.close()
