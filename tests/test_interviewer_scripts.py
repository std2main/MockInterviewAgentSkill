import os
import sys
import tempfile
import sqlite3
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(project_root, '.agent', 'skills', 'mock-interviewer', 'scripts'))
sys.path.append(os.path.join(project_root, 'scripts'))

import generate_report
import log_to_db

class TestInterviewerScripts(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.test_date = "20990101"
        self.test_score = 9
        self.test_feedback = "Excellent performancenon algorithms."
        self.test_time = "O(log N)"
        self.test_space = "O(N)"
        
        # Override project root in log_to_db and generate_report so we don't mess up real data
        self.old_generate_report_project_root = generate_report_project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(generate_report.__file__))))))
        # Wait, generate_report computes it dynamically inside the function.
        # So we can't easily mock it without patch. We'll use unittest.mock.patch
        
    def test_end_to_end(self):
        from unittest.mock import patch
        
        with patch('os.path.abspath') as mock_abspath:
            mock_abspath.return_value = os.path.join(self.test_dir.name, '.agent', 'skills', 'mock-interviewer', 'scripts', 'mock.py')
            
            # Create the nested dir so abspath logic works
            os.makedirs(os.path.dirname(mock_abspath.return_value), exist_ok=True)
            
            # Generate Report
            generate_report.generate_report(
                self.test_date, 
                self.test_score, 
                self.test_feedback, 
                self.test_time, 
                self.test_space
            )
            
            expected_log_path = os.path.join(self.test_dir.name, "interviews", f"log_{self.test_date}.md")
            self.assertTrue(os.path.exists(expected_log_path))
            
            with open(expected_log_path, 'r') as f:
                content = f.read()
                self.assertIn("9/10", content)
                self.assertIn("Excellent performancenon algorithms.", content)
                self.assertIn("O(log N)", content)
                self.assertIn("O(N)", content)
                
            # Test log_to_db
            db_path = os.path.join(self.test_dir.name, "interviews", "records.db")
            conn = log_to_db.setup_db(db_path)
            
            log_data = log_to_db.parse_markdown_log(expected_log_path)
            self.assertEqual(log_data['date'], self.test_date)
            self.assertEqual(log_data['score'], self.test_score)
            self.assertEqual(log_data['time_complexity'], self.test_time)
            self.assertEqual(log_data['space_complexity'], self.test_space)
            self.assertEqual(log_data['feedback'], self.test_feedback)
            
            log_to_db.insert_log(conn, log_data)
            
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM interview_logs")
            rows = cursor.fetchall()
            
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0][1], self.test_date)
            self.assertEqual(rows[0][2], self.test_score)
            self.assertEqual(rows[0][3], self.test_time)
            self.assertEqual(rows[0][4], self.test_space)
            self.assertEqual(rows[0][5], self.test_feedback)
            
            conn.close()

if __name__ == '__main__':
    unittest.main()
