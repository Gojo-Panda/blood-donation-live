import os
import sqlite3
import psycopg2
from werkzeug.security import generate_password_hash

def init_db():
    db_url = os.environ.get('POSTGRES_URL', os.environ.get('DATABASE_URL'))
    conn = None
    
    try:
        if db_url:
            print("Connecting to Cloud PostgreSQL...")
            conn = psycopg2.connect(db_url)
            cursor = conn.cursor()
            # Create users table (Dropping first to recreate with new schema)
            cursor.execute('DROP TABLE IF EXISTS users CASCADE')
            cursor.execute('''
                CREATE TABLE users (
                    id SERIAL PRIMARY KEY,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    blood_group TEXT NOT NULL,
                    last_donation_date TEXT,
                    age INTEGER,
                    phone TEXT,
                    address TEXT,
                    preferred_slot TEXT,
                    first_time_donor BOOLEAN DEFAULT FALSE,
                    recent_medication BOOLEAN DEFAULT FALSE,
                    recent_tattoos BOOLEAN DEFAULT FALSE,
                    legal_consent BOOLEAN DEFAULT FALSE
                )
            ''')

            # Drop and Re-create camps table to avoid duplicates natively without conflict keys
            cursor.execute('DROP TABLE IF EXISTS camps CASCADE')
            cursor.execute('''
                CREATE TABLE camps (
                    id SERIAL PRIMARY KEY,
                    camp_name TEXT NOT NULL,
                    location TEXT NOT NULL,
                    date TEXT NOT NULL
                )
            ''')

            # Seed users
            users = [
                ('John', 'Doe', 'john@example.com', generate_password_hash('password123'), 'O+', '2023-10-15', 30, '555-0100', '123 Fake St', 'Morning', False, False, False, True),
                ('Jane', 'Smith', 'jane@example.com', generate_password_hash('password123'), 'A-', '2024-01-20', 25, '555-0101', '456 Test Ave', 'Afternoon', False, False, False, True),
                ('Alice', 'Johnson', 'alice@example.com', generate_password_hash('password123'), 'B+', '2023-11-05', 28, '555-0102', '789 Demo Blvd', 'Evening', False, False, False, True)
            ]
            cursor.executemany('''
                INSERT INTO users (first_name, last_name, email, password_hash, blood_group, last_donation_date, age, phone, address, preferred_slot, first_time_donor, recent_medication, recent_tattoos, legal_consent) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) 
                ON CONFLICT (email) DO NOTHING
            ''', users)
            
            camps = [
                ('City General Hospital Camp', '123 Main St, Downtown', '2024-05-15'),
                ('Community Center Drive', '456 Oak St, Suburbs', '2024-06-10'),
                ('University Blood Drive', 'Student Union Building', '2024-04-22')
            ]
            cursor.executemany('INSERT INTO camps (camp_name, location, date) VALUES (%s, %s, %s)', camps)
            print("Cloud Database initialized and seeded.")

        else:
            print("Connecting to Local SQLite...")
            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            
            cursor.execute('DROP TABLE IF EXISTS users')
            cursor.execute('''
                CREATE TABLE users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    blood_group TEXT NOT NULL,
                    last_donation_date TEXT,
                    age INTEGER,
                    phone TEXT,
                    address TEXT,
                    preferred_slot TEXT,
                    first_time_donor BOOLEAN DEFAULT 0,
                    recent_medication BOOLEAN DEFAULT 0,
                    recent_tattoos BOOLEAN DEFAULT 0,
                    legal_consent BOOLEAN DEFAULT 0
                )
            ''')
            
            cursor.execute('DROP TABLE IF EXISTS camps')
            cursor.execute('''
                CREATE TABLE camps (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    camp_name TEXT NOT NULL,
                    location TEXT NOT NULL,
                    date TEXT NOT NULL
                )
            ''')
            
            users = [
                ('John', 'Doe', 'john@example.com', generate_password_hash('password123'), 'O+', '2023-10-15', 30, '555-0100', '123 Fake St', 'Morning', 0, 0, 0, 1),
                ('Jane', 'Smith', 'jane@example.com', generate_password_hash('password123'), 'A-', '', 25, '555-0101', '456 Test Ave', 'Afternoon', 0, 0, 0, 1),
                ('Alice', 'Johnson', 'alice@example.com', generate_password_hash('password123'), 'B+', '2023-11-05', 28, '555-0102', '789 Demo Blvd', 'Evening', 0, 0, 0, 1)
            ]
            cursor.executemany('INSERT OR IGNORE INTO users (first_name, last_name, email, password_hash, blood_group, last_donation_date, age, phone, address, preferred_slot, first_time_donor, recent_medication, recent_tattoos, legal_consent) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', users)
            
            camps = [
                ('City General Hospital Camp', '123 Main St, Downtown', '2025-05-15'),
                ('Community Center Drive', '456 Oak St, Suburbs', '2025-06-10'),
                ('University Blood Drive', 'Student Union Building', '2025-04-22')
            ]
            cursor.executemany('INSERT INTO camps (camp_name, location, date) VALUES (?, ?, ?)', camps)
            print("Local SQLite initialized and seeded.")

        conn.commit()
    except Exception as e:
        print(f"Failed to initialize database: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    init_db()
