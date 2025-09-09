import psutil, time, getpass, subprocess, json
from FocusRecorder import utls

def get_focus():
    try:
        # Get the frontmost application using AppleScript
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
            return (app_name, window_title)
        else:
            return ("Unknown", "Unknown")
            
    except Exception as e:
        print(f"Error getting focus: {e}")
        return ("Unknown", "Unknown")

def run():
    sqlserver = utls.sqlServer()
    if sqlserver.config['manager']['autoErase']:
        sqlserver.run(
            f'''
                delete from focus 
                where       user = '{getpass.getuser()[:20] if sqlserver.config['user'] == '' else sqlserver.config['user']}'
                and         time < {int(time.time() - sqlserver.config['manager']['remainData'])}
            '''
        )
    focus = get_focus()
    sqlserver.run(
        f'''
            insert into focus values (
                {int(time.time())},
                '{getpass.getuser()[:20] if sqlserver.config['user'] == '' else sqlserver.config['user']}',
                '{focus[0][:100]}',
                '{focus[1][:100]}'
            )
        '''
    )
