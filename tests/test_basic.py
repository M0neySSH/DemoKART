import unittest
import sys
import os
import sqlite3

# Add parent directory to path to import main
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import generate_unique_id, create_required_tables, db_path

class TestDemoKART(unittest.TestCase):
    
    def test_unique_id_generation(self):
        """UNIT TEST: Verify ID format"""
        uid = generate_unique_id()
        self.assertEqual(len(uid), 6)
        self.assertTrue(uid.isalnum())

    def test_database_setup(self):
        """INTEGRATION TEST: Verify DB tables creation"""
        # Ensure tables exist
        create_required_tables()
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        # Check Users Table
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        self.assertIsNotNone(cur.fetchone())
        
        # Check Shop Table
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='shop'")
        self.assertIsNotNone(cur.fetchone())
        
        conn.close()

if __name__ == '__main__':
    unittest.main()
