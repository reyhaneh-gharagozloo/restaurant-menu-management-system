import mysql.connector
import logging
import config
from DML import insert_admin_data,insert_category_data
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
database_name=config.database_name
database_config=config.database_config
logging.basicConfig(level=logging.INFO,filename='project.log',format=f"%(asctime)s - %(levelname)s - %(message)s")

def drop_n_create_database(db_name):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config)
        cur=conn.cursor()
        cur.execute(f'DROP DATABASE IF EXISTS {db_name}')
        cur.execute(f'CREATE DATABASE IF NOT EXISTS {db_name}')
        conn.commit()
        logging.info(f"database {db_name} created successfully.")
        print(f"database {db_name} created successfully.")
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
    
def create_table_admin(db_name):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor()
        SQL_Query="""
        create table admin(
                            `admin_id` int unsigned not null auto_increment primary key,
                            `username` varchar(50) unique not null,
                            `password` varchar(255) not null,
                            `created_at` datetime default current_timestamp,
                            `last_update` datetime default current_timestamp on update current_timestamp);
        """
        cur.execute(SQL_Query)
        conn.commit()
        logging.info('table admin create successfully.')
        print('new table create successfully.')
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()    

def create_table_category(db_name):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor()
        SQL_Query="""
        create table category(
                            `category_id` int unsigned not null auto_increment primary key,
                            `name` varchar(50) not null,
                            `image` varchar(150) not null,
                            `created_at` datetime default current_timestamp,
                            `last_update` datetime default current_timestamp on update current_timestamp);
        """
        cur.execute(SQL_Query)
        conn.commit()
        logging.info('table category create successfully.')
        print('new table create successfully.')
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()    
            
def create_table_food(db_name):
    conn=None
    cur=None
    try:
        conn=mysql.connector.connect(**database_config,database=database_name)
        cur=conn.cursor()
        SQL_Query="""
        create table food(
                            `food_id` int unsigned not null auto_increment primary key,
                            `category_id` int unsigned not null,
                            `name` varchar(150) not null,
                            `description` varchar(200) not null,
                            `price` int unsigned not null,
                            `image` varchar(150) not null,
                            `status` enum('existing','Out of stock') not null,
                            `created_at` datetime default current_timestamp,
                            `last_update` datetime default current_timestamp on update current_timestamp,
                            foreign key (category_id) references category(category_id));
        """
        cur.execute(SQL_Query)
        conn.commit()
        logging.info('table food create successfully.')
        print('new table create successfully.')
    except Exception as e:
        logging.exception(f"error occured , error:{repr(e)}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()    


            
if __name__=='__main__':
    db_name=database_name
    drop_n_create_database(db_name)
    create_table_admin(db_name)
    create_table_category(db_name)
    create_table_food(db_name)
    password='1234'
    insert_admin_data("123456789", generate_password_hash(password))
    insert_category_data("دسر","deser.png")
    insert_category_data("نوشیدنی","drink.png")
    insert_category_data("همبرگر","hamberger.png")
    insert_category_data("غذا اصلی","main_food.png")
    insert_category_data("پیش غذا","pishghaza.png")
    insert_category_data("پیتزا","pizza.png")
    insert_category_data("سالاد","salad.png")
    insert_category_data("سوخاری","sokhari.png")
    