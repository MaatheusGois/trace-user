from FocusRecorder import utls
import sqlite3
def run():
    print('NOTICE: You are using command mode. All commands you input, including database operations (insert, delete, query, update), will be executed unconditionally with highest privileges and auto-committed on exit. If you are unsure about the risks of command mode, please exit.')
    sqlserver = utls.sqlServer()
    while True:
        temp = input('SQL > ')
        if temp.startswith('exit'): return
        sql = ''
        rownum = 1
        while ';' not in temp:
            sql += (temp + '\n')
            rownum += 1
            temp = input(str(rownum).ljust(6))
        sql += (temp + '\n')
        try:
            utls.printServer.print(sqlserver.run(sql))
        except sqlite3.Error as e:
            print('Please check command syntax')
            print(f'Error: {e}')
        except:
            pass