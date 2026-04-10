import os
import sys
import time
import shutil
from datetime import datetime

def setup_session(problem_name, difficulty, language="python"):
    # This script is located in .agent/skills/mock-interviewer/scripts/
    # So base_dir is 5 levels up: interviewer/
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    interviews_dir = os.path.join(base_dir, "interviews")
    os.makedirs(interviews_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    clean_name = problem_name.replace(" ", "_").replace("/", "-")
    folder_name = f"session_{timestamp}_{difficulty}_{clean_name}"
    
    session_dir = os.path.join(interviews_dir, folder_name)
    os.makedirs(session_dir, exist_ok=True)
    
    snapshots_dir = os.path.join(session_dir, "snapshots")
    os.makedirs(snapshots_dir, exist_ok=True)
    
    # Create initial files
    problem_file = os.path.join(session_dir, "problem.md")
    with open(problem_file, "w") as f:
        f.write(f"# {problem_name} ({difficulty})\n\n<!-- Agent will populate this -->\n")
        
    if language.lower() == "sql":
        ext = "sql"
        template = "/*\n--- PSEUDOCODE / SCRATCHPAD ---\n\n\n\n-------------------------------\n*/\n\n-- Write your SQL query here\n"
    else:
        ext = "py"
        template = '"""\n--- PSEUDOCODE / SCRATCHPAD ---\n\n\n\n-------------------------------\n"""\n\n# Write your solution here\n'
        
    solution_file = os.path.join(session_dir, f"solution.{ext}")
    with open(solution_file, "w") as f:
        f.write(template)
        
    log_file = os.path.join(session_dir, "log.md")
    with open(log_file, "w", encoding="utf-8") as f:
        f.write(f"# Interview Log\n\n- Problem: {problem_name}\n- Difficulty: {difficulty}\n- Started: {timestamp}\n\n## Timeline\n\n")
        
    print(f"SESSION_READY: {session_dir}")
    return session_dir, solution_file, snapshots_dir, log_file

def get_latest_mtime_in_dir(directory):
    latest_time = 0
    latest_file = None
    if not os.path.isdir(directory):
        return 0, None
    for root, dirs, files in os.walk(directory):
        # Ignore snapshot folder
        if 'snapshots' in root:
            continue
        for f in files:
            if f.startswith('.') and f != '.heartbeat':
                continue
            if f.endswith(('.py', '.js', '.java', '.cpp', '.c', '.go', '.ts', '.sql')) or f == '.heartbeat':
                path = os.path.join(root, f)
                try:
                    mtime = os.path.getmtime(path)
                    if mtime > latest_time:
                        latest_time = mtime
                        latest_file = path
                except OSError:
                    continue
    return latest_time, latest_file

def main():
    if len(sys.argv) < 4 or sys.argv[1] != "init":
        print("Usage: python watcher.py init <problem_name> <difficulty> [language]")
        print("Example: python watcher.py init \"Number of Islands\" \"Medium\"")
        print("Example: python watcher.py init \"Department Highest Salary\" \"Medium\" \"sql\"")
        sys.exit(1)
        
    problem_name = sys.argv[2]
    difficulty = sys.argv[3]
    language = sys.argv[4] if len(sys.argv) > 4 else "python"
    
    session_dir, solution_file, snapshots_dir, log_file = setup_session(problem_name, difficulty, language)
    print(f"[{time.strftime('%X')}] Started watching directory: {session_dir}")
    
    inactivity_threshold = 180 # seconds
    stuck_triggered = False
    
    # Initialize last_mtime
    last_mtime, _ = get_latest_mtime_in_dir(session_dir)
    if last_mtime == 0:
        last_mtime = time.time()
    
    try:
        while True:
            time.sleep(5)
            current_mtime, current_file = get_latest_mtime_in_dir(session_dir)
            current_time = time.time()
            
            # Case 1: Code was modified
            if current_mtime > last_mtime:
                stuck_triggered = False # Reset stuck flag
                last_mtime = current_mtime
                if current_file and current_file.endswith('.heartbeat'):
                    print(f"\n[{time.strftime('%X')}] Heartbeat detected. Resetting timer.")
                else:
                    print(f"\n[{time.strftime('%X')}] Code changed in {current_file}.")
                    
                    # Take snapshot and Log
                    if current_file:
                        _, ext = os.path.splitext(current_file)
                        snapshot_name = f"snapshot_{int(current_time)}{ext}"
                        snapshot_path = os.path.join(snapshots_dir, snapshot_name)
                        shutil.copy2(current_file, snapshot_path)
                        print(f"[{time.strftime('%X')}] Saved snapshot: {snapshot_name}")
                        
                        with open(log_file, "a", encoding="utf-8") as f:
                            f.write(f"- [{time.strftime('%X')}] 候选人修改了代码。自动存档快照：`{snapshot_name}`\n")
            
            # Case 2: Code is idle
            else:
                idle_time = current_time - last_mtime
                if idle_time > inactivity_threshold and not stuck_triggered:
                    print(f"\n[{time.strftime('%X')}] Inactivity detected (> {inactivity_threshold}s). Triggering voice prompt...")
                    
                    with open(log_file, "a", encoding="utf-8") as f:
                        f.write(f"- [{time.strftime('%X')}] 候选人超过 {inactivity_threshold} 秒未编写代码，程序自动触发语音提示防卡壳。\n")
                        
                    os.system('edge-playback --rate=+0% --voice en-IN-PrabhatNeural --text "Um, it looks like you might be stuck. Feel free to explain your thoughts or ask for a hint if needed."')
                    stuck_triggered = True # Trigger once per stuck session
                    
    except KeyboardInterrupt:
        print("\nWatcher terminated by user.")
    except Exception as e:
        print(f"\nError in watcher loop: {e}")

if __name__ == "__main__":
    main()
