"""
Migration script to rename video_url to video_file in lessons table
Run this script once to update your database schema
"""
import sqlite3
import os

def migrate_database():
    db_path = os.path.join(os.path.dirname(__file__), 'app.db')
    
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if video_url column exists
        cursor.execute("PRAGMA table_info(lessons)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if 'video_url' in columns and 'video_file' not in columns:
            print("Migrating video_url to video_file...")
            
            # SQLite doesn't support RENAME COLUMN directly in older versions
            # So we'll use ALTER TABLE approach
            cursor.execute("""
                CREATE TABLE lessons_new (
                    id INTEGER PRIMARY KEY,
                    title VARCHAR(100) NOT NULL,
                    content TEXT,
                    video_file VARCHAR(200),
                    duration INTEGER,
                    "order" INTEGER DEFAULT 0,
                    module_id INTEGER NOT NULL,
                    FOREIGN KEY(module_id) REFERENCES modules(id)
                )
            """)
            
            # Copy data from old table to new table
            cursor.execute("""
                INSERT INTO lessons_new (id, title, content, video_file, duration, "order", module_id)
                SELECT id, title, content, video_url, duration, "order", module_id
                FROM lessons
            """)
            
            # Drop old table and rename new table
            cursor.execute("DROP TABLE lessons")
            cursor.execute("ALTER TABLE lessons_new RENAME TO lessons")
            
            conn.commit()
            print("✓ Migration completed successfully!")
            print("  - Renamed column: video_url → video_file")
            
        elif 'video_file' in columns:
            print("✓ Database already migrated (video_file column exists)")
        else:
            print("⚠ Unexpected database state. Please check your schema.")
            
    except Exception as e:
        conn.rollback()
        print(f"✗ Migration failed: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    print("=" * 50)
    print("Database Migration: video_url → video_file")
    print("=" * 50)
    migrate_database()
    print("=" * 50)
