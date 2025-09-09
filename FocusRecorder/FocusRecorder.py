#!/usr/bin/env python
import argparse, os, sys, platform
sys.path.append(os.getcwd())
from FocusRecorder import default, tags, status, command, utls, init
# Use appropriate record module based on platform
if platform.system() == 'Darwin':  # macOS
    try:
        from FocusRecorder import record_macos as record
    except ImportError:
        print("macOS record module not available, using fallback")
        from FocusRecorder import record
elif platform.system() == 'Windows':
    from FocusRecorder import record
else:  # Linux and others - would need separate implementation
    print("Platform not fully supported, using default record module")
    from FocusRecorder import record

def main():
    parser = argparse.ArgumentParser(description='Record computer usage time')
    parser.add_argument('--user', '-u', help='Login with specified user', default = '')
    parser.add_argument('--tags', '-t', help='View usage by tags', action='store_true')
    parser.add_argument('--status', '-s', help='View database status', action = 'store_true')
    parser.add_argument('--command', '-c', help='Use SQL for management and custom queries', action = 'store_true')
    parser.add_argument('--record', '-r', help='Record current active window once', action='store_true')
    parser.add_argument('--setting', help='Configure default parameters', action='store_true')
    parser.add_argument('--init', help='Start recording service', action='store_true')
    args = parser.parse_args()

    if args.tags:
        tags.run(args.user[:20])
    elif args.status:
        status.run()
    elif args.command:
        command.run()
    elif args.record:
        record.run()
    elif args.setting:
        utls.sqlServer()
        import subprocess, platform
        config_path = os.path.join(os.path.expanduser('~'), 'FocusRecorder', 'config.json')
        if platform.system() == 'Darwin':  # macOS
            subprocess.run(['open', config_path])
        elif platform.system() == 'Windows':
            os.startfile(config_path)
        else:  # Linux and others
            subprocess.run(['xdg-open', config_path])
    elif args.init:
        init.run()
    else:
        default.run(args.user[:20])

if __name__ == '__main__':
    main()