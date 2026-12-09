import sqlite3
from datetime import date


class EventDatabase:
    def __init__(self, db_name='events.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_table()
    
    def _create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS events
                             (id INTEGER PRIMARY KEY AUTOINCREMENT,
                              event_date DATE NOT NULL,
                              event_name TEXT NOT NULL)""")
        self.conn.commit()
    
    def add_event(self, event_name, event_date):
        self.cursor.execute("INSERT INTO events (event_date, event_name) VALUES (?, ?)",
                          (event_date.isoformat(), event_name))
        self.conn.commit()
    
    def get_events_by_month(self, year, month):
        self.cursor.execute("""SELECT id, event_date, event_name 
                              FROM events 
                              WHERE strftime('%Y', event_date) = ? 
                              AND strftime('%m', event_date) = ?
                              ORDER BY event_date""",
                          (str(year), f"{month:02d}"))
        return self.cursor.fetchall()
    
    def close(self):
        self.conn.close()