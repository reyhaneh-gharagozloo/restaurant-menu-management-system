#in the name of god
import mysql.connector
import logging
import config
database_name=config.database_name
database_config=config.database_config
logging.basicConfig(level=logging.INFO,filename='project.log',format=f"%(asctime)s - %(levelname)s - %(message)s")


def get_admin_by_username(username):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select * from admin where username=%s ;
        """
        cur.execute(SQL_Query,(username,))
        data=cur.fetchone()
        return data
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return None
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     

def get_categories_data():
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select * from category;
        """
        cur.execute(SQL_Query)
        data=cur.fetchall()
        return data
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return []
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     


def get_foods_data():
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select * from food;
        """
        cur.execute(SQL_Query)
        data=cur.fetchall()
        return data
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return []
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     



def get_category_name(category_id):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select name from category where category_id=%s ;
        """
        cur.execute(SQL_Query,(category_id,))
        data=cur.fetchone()
        return data["name"]
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return None
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     


def get_food_data_by_id(food_id):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select * from food where food_id=%s;
        """
        cur.execute(SQL_Query,(food_id,))
        data=cur.fetchone()
        return data
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return None
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     
            
            
def get_foods_data_by_category_data(category_id):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor(dictionary=True)
        SQL_Query="""
        select * from food where category_id=%s;
        """
        cur.execute(SQL_Query,(category_id,))
        data=cur.fetchall()
        return data
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return []
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()     