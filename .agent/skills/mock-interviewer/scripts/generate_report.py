#!/usr/bin/env python3
import argparse
import os
from datetime import datetime

def generate_report(date, score, feedback, time_complexity, space_complexity, communication, terminology):
    # Ensure interviews dict exists
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    interviews_dir = os.path.join(project_root, "interviews")
    os.makedirs(interviews_dir, exist_ok=True)
    
    filename = f"log_{date}.md"
    filepath = os.path.join(interviews_dir, filename)
    
    report_content = f"""# Mock Interview Report: {date}

## Overview
- **Score**: {score}/10
- **Date**: {date}

## Complexity Analysis
- **Time Complexity**: {time_complexity}
- **Space Complexity**: {space_complexity}

## Interviewer Feedback
{feedback}

## Language & Communication
{communication}

## Technical Terminology
{terminology}
"""

    with open(filepath, "w") as f:
        f.write(report_content)
    
    print(f"Report successfully generated at: {filepath}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Mock Interview Report")
    parser.add_argument("--date", type=str, required=True, help="Date in YYYYMMDD format", default=datetime.now().strftime("%Y%m%d"))
    parser.add_argument("--score", type=int, required=True, help="Overall score out of 10")
    parser.add_argument("--feedback", type=str, required=True, help="General feedback from the interviewer")
    parser.add_argument("--time", type=str, required=True, help="Time Complexity (e.g., O(N))")
    parser.add_argument("--space", type=str, required=True, help="Space Complexity (e.g., O(1))")
    parser.add_argument("--communication", type=str, required=True, help="Feedback concerning spoken English fluency and syntax")
    parser.add_argument("--terminology", type=str, required=True, help="Feedback concerning accuracy of technical vocabulary")
    
    args = parser.parse_args()
    generate_report(args.date, args.score, args.feedback, args.time, args.space, args.communication, args.terminology)
