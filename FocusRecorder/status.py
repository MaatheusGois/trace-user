import prettytable, os
from FocusRecorder import utls
def run():
    sqlserver = utls.sqlServer()
    print(f"Database file location: {sqlserver.config['datafile']}")
    print(f"Database file size: {round(os.path.getsize(sqlserver.config['datafile'])/1024/1024, 2)} MB")
    print('Data volume per user')
    table = prettytable.from_db_cursor(
        sqlserver.run(
            '''
            select  user User,
                    count(*) Records
            from    focus
            group by user
            '''
        )
    )
    print(table)