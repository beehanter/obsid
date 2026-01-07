import json
import sqlite3
import os

# --- Configuration ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(os.path.dirname(SCRIPT_DIR), 'sqlite_graph.db')
MEMORY_FILE = os.path.join(os.path.dirname(SCRIPT_DIR), 'memory.jsonl')

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def migrate_data():
    """Reads data from memory.jsonl and migrates it to the SQLite database."""
    if not os.path.exists(MEMORY_FILE):
        print(f"Error: Memory file not found at {MEMORY_FILE}")
        return

    conn = get_db_connection()
    cursor = conn.cursor()

    nodes_to_insert = []
    edges_to_insert = []

    print("Reading from memory.jsonl...")
    with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                record = json.loads(line)
                record_type = record.get('type')
                
                if record_type == 'entity':
                    name = record.get('name')
                    entity_type = record.get('entityType', 'unknown')
                    # Store observations in the properties column as JSON
                    properties = json.dumps({"observations": record.get('observations', [])})
                    nodes_to_insert.append((name, entity_type, properties))

                elif record_type == 'relation':
                    source = record.get('from')
                    target = record.get('to')
                    rel_type = record.get('relationType')
                    if source and target and rel_type:
                        edges_to_insert.append((source, target, rel_type))

            except json.JSONDecodeError:
                print(f"Warning: Skipping invalid JSON line: {line.strip()}")

    try:
        with conn:
            # Insert nodes, ignoring duplicates
            print(f"Inserting {len(nodes_to_insert)} nodes...")
            cursor.executemany(
                "INSERT OR IGNORE INTO nodes (name, type, properties) VALUES (?, ?, ?)",
                nodes_to_insert
            )
            print(f"{cursor.rowcount} new nodes inserted.")

            # Insert edges
            print(f"Inserting {len(edges_to_insert)} edges...")
            edge_insert_count = 0
            for source_name, target_name, rel_type in edges_to_insert:
                cursor.execute("SELECT id FROM nodes WHERE name = ?", (source_name,))
                source_id = cursor.fetchone()
                cursor.execute("SELECT id FROM nodes WHERE name = ?", (target_name,))
                target_id = cursor.fetchone()

                if source_id and target_id:
                    # Check if the edge already exists
                    cursor.execute(
                        "SELECT 1 FROM edges WHERE source_id = ? AND target_id = ? AND type = ?",
                        (source_id[0], target_id[0], rel_type)
                    )
                    if cursor.fetchone() is None:
                        cursor.execute(
                            "INSERT INTO edges (source_id, target_id, type) VALUES (?, ?, ?)",
                            (source_id[0], target_id[0], rel_type)
                        )
                        edge_insert_count += 1
            print(f"{edge_insert_count} new edges inserted.")

        print("\nMigration completed successfully!")

    except sqlite3.Error as e:
        print(f"An error occurred during database operations: {e}")
    finally:
        conn.close()
        print("Database connection closed.")


if __name__ == '__main__':
    migrate_data()