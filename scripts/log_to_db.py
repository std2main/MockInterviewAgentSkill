#!/usr/bin/env python3
import sqlite3
import os
import argparse
import re

def setup_db(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interview_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            score INTEGER,
            time_complexity TEXT,
            space_complexity TEXT,
            feedback TEXT
        )
    ''')
    conn.commit()
    return conn

def parse_markdown_log(filepath):
    with open(filepath, "r") as f:
        content = f.read()

    # Extract info using regex
    date_match = re.search(r"## Overview\n- \*\*Score\*\*: (\d+)/10\n- \*\*Date\*\*: (\d{8})", content)
    complexity_match = re.search(r"## Complexity Analysis\n- \*\*Time Complexity\*\*: (.*?)\n- \*\*Space Complexity\*\*: (.*?)(\n|$)", content)
    feedback_match = re.search(r"## Interviewer Feedback\n(.*)", content, re.DOTALL)
    
    if not date_match or not complexity_match or not feedback_match:
        raise ValueError(f"Could not parse required fields from {filepath}")
        
    score = int(date_match.group(1))
    date = date_match.group(2)
    time_complexity = complexity_match.group(1).strip()
    space_complexity = complexity_match.group(2).strip()
    feedback = feedback_match.group(1).strip()
    
    return {
        "date": date,
        "score": score,
        "time_complexity": time_complexity,
        "space_complexity": space_complexity,
        "feedback": feedback
    }

def insert_log(conn, log_data):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO interview_logs (date, score, time_complexity, space_complexity, feedback)
        VALUES (?, ?, ?, ?, ?)
    ''', (log_data['date'], log_data['score'], log_data['time_complexity'], log_data['space_complexity'], log_data['feedback']))
    conn.commit()

def main():
    parser = argparse.ArgumentParser(description="Parse interview log and save to SQLite DB")
    parser.add_argument("--log-file", type=str, required=True, help="Path to the markdown log file")
    args = parser.parse_args()
    
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(project_root, "interviews", "records.db")
    
    # Ensure interviews dir exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    conn = setup_db(db_path)
    try:
        log_data = parse_markdown_log(args.log_file)
        insert_log(conn, log_data)
        print(f"Successfully inserted log for {log_data['date']} into database.")
    except Exception as e:
        print(f"Error processing log: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    main()
