#in the name of god
import mysql.connector
import logging
import config
database_name=config.database_name
database_config=config.database_config
logging.basicConfig(level=logging.INFO,filename='project.log',format=f"%(asctime)s - %(levelname)s - %(message)s")

def insert_admin_data(username,password):
    conn=None
    cur=None
    try:
        conn = mysql.connector.connect(**database_config, database=database_name)
        cur = conn.cursor()
        SQL_Query= """
        INSERT INTO admin(username,password)
        VALUES (%s,%s);
        """
        cur.execute(SQL_Query,(username,password))
        conn.commit()
        logging.info('admin data inserted successfully.')
        print('insert successfully')
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
            
def insert_category_data(name,image):
    conn=None
    cur=None
    try:
        conn = mysql.connector.connect(**database_config, database=database_name)
        cur = conn.cursor()
        SQL_Query= """
        INSERT INTO category(name,image)
        VALUES (%s,%s);
        """
        cur.execute(SQL_Query,(name,image))
        conn.commit()
        logging.info('category data inserted successfully.')
        print('insert successfully')
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
            
def insert_food_data(category_id,name,description,price,image,status):
    conn=None
    cur=None
    try:
        conn = mysql.connector.connect(**database_config, database=database_name)
        cur = conn.cursor()
        SQL_Query= """
        INSERT INTO food(category_id,name,description,price,image,status)
        VALUES (%s,%s,%s,%s,%s,%s);
        """
        cur.execute(SQL_Query,(category_id,name,description,price,image,status))
        conn.commit()
        logging.info('food data inserted successfully.')
        print('insert successfully')
        return True
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return False
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
            
def delete_food_data(food_id):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor()
        SQL_Query="""
        delete from food where food_id=%s;
        """
        cur.execute(SQL_Query,(food_id,))
        conn.commit()
        return True
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return False
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def update_food_data(category_id,name,description,price,image,status,food_id):
    conn=None
    cur=None
    try:
        conn = mysql.connector.connect(**database_config, database=database_name)
        cur = conn.cursor()
        SQL_Query= """
        UPDATE food SET category_id=%s,name=%s,description=%s,price=%s,image=%s,status=%s where food_id=%s ;
        """
        cur.execute(SQL_Query,(category_id,name,description,price,image,status,food_id))
        conn.commit()
        logging.info('food data inserted successfully.')
        print('insert successfully')
        return True
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
        return False
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()