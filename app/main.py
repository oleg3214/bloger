import os
from dotenv import load_dotenv
import psycopg
from psycopg import sql

def connect_to_db():
    """Create connection to PostgreSQL database"""
    try:
        # Load environment variables
        load_dotenv()
        
        # Get database URL from environment
        db_url = os.getenv('DATABASE_URL')
        
        if not db_url:
            raise Exception("DATABASE_URL environment variable not set")
        
        # Connect to database
        conn = psycopg.connect(db_url)
        print("Successfully connected to database")
        return conn
        
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

def check_user_table_exists(conn):
    """Check if user table exists in database"""
    try:
        with conn.cursor() as cur:
            # Check if users table exists
            cur.execute("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = 'users'
                );
            """)
            table_exists = cur.fetchone()[0]
            
            if table_exists:
                print("User table exists in database")
                # Show table structure
                cur.execute("""
                    SELECT column_name, data_type, is_nullable, column_default
                    FROM information_schema.columns
                    WHERE table_name = 'users'
                    ORDER BY ordinal_position;
                """)
                columns = cur.fetchall()
                print("Table structure:")
                for col in columns:
                    print(f"  {col[0]} ({col[1]}) - {col[2]} - {col[3]}")
            else:
                print("User table does not exist in database")
                
    except Exception as e:
        print(f"Error checking user table: {e}")

def main():
    # Connect to database
    conn = connect_to_db()
    
    if conn:
        # Check if user table exists
        check_user_table_exists(conn)
        
        # Close connection
        conn.close()
        print("Database connection closed")

if __name__ == "__main__":
    main()
