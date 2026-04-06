import os
import sys
import time
import shutil

def get_latest_mtime_in_dir(directory):
    # Only watch sensible code file extensions inside the given directory, ignores snapshots and hidden files
    latest_time = 0
    latest_file = None
    if not os.path.isdir(directory):
        return 0, None
    for root, dirs, files in os.walk(directory):
        for f in files:
            if f.startswith('snapshot_') or f.startswith('.'):
                continue
            if f.endswith(('.py', '.js', '.java', '.cpp', '.c', '.go', '.ts')):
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
    if len(sys.argv) < 2:
        print("Usage: python watcher.py <session_directory>")
        sys.exit(1)
        
    session_dir = sys.argv[1]
    os.makedirs(session_dir, exist_ok=True)
    print(f"[{time.strftime('%X')}] Started watching directory: {session_dir}")
    
    inactivity_threshold = 60 # seconds
    
    last_mtime = 0
    last_snapshot_time = 0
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
                print(f"\n[{time.strftime('%X')}] Code changed in {current_file}.")
                
                # Take snapshot
                if current_file:
                    snapshot_name = f"snapshot_{int(current_time)}.py"
                    snapshot_path = os.path.join(session_dir, snapshot_name)
                    shutil.copy2(current_file, snapshot_path)
                    print(f"[{time.strftime('%X')}] Saved snapshot: {snapshot_name}")
            
            # Case 2: Code is idle
            else:
                idle_time = current_time - last_mtime
                if idle_time > inactivity_threshold and not stuck_triggered:
                    print(f"\n[{time.strftime('%X')}] Inactivity detected (> {inactivity_threshold}s). Triggering voice prompt...")
                    os.system('edge-playback --rate=+0% --voice en-IN-PrabhatNeural --text "Um, it looks like you might be stuck. Feel free to explain your thoughts or ask for a hint if needed."')
                    stuck_triggered = True # Trigger once per stuck session
                    # It will reset when they modify the code again.
                    
    except KeyboardInterrupt:
        print("\nWatcher terminated by user.")
    except Exception as e:
        print(f"\nError in watcher loop: {e}")

if __name__ == "__main__":
    main()
