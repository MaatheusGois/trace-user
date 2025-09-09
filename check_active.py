#!/usr/bin/env python3
import subprocess

def get_active_app():
    try:
        script = '''
        tell application "System Events"
            set frontApp to name of first application process whose frontmost is true
            tell process frontApp
                set windowTitle to ""
                try
                    set windowTitle to name of front window
                end try
            end tell
            return frontApp & "|" & windowTitle
        end tell
        '''
        
        result = subprocess.run(['osascript', '-e', script], 
                              capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0 and result.stdout.strip():
            parts = result.stdout.strip().split('|', 1)
            app_name = parts[0] if parts else "Unknown"
            window_title = parts[1] if len(parts) > 1 else ""
            return app_name, window_title
        else:
            return "Unknown", "Unknown"
            
    except Exception as e:
        print(f"Error: {e}")
        return "Unknown", "Unknown"

if __name__ == "__main__":
    app, title = get_active_app()
    print(f"Active App: {app}")
    print(f"Window Title: {title}")
