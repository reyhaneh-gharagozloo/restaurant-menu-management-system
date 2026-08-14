import os

database_config={'host':os.environ.get('database_host'),'user':os.environ.get('database_user'),'password':os.environ.get('database_password')}
database_name=os.environ.get('database')
SECRET_KEY=os.environ.get('SECRET_KEY')