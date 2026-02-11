import psycopg2
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

db_name = os.environ.get('odoo_db_name')
user = os.environ.get('odoo_db_user')
password = os.environ.get('odoo_db_password')
host = os.environ.get('odoo_db_host')
print(password,"passworrrrrrrrrrrrrrred")
print(user,"passworrrrrrrrrrrrrrred")


def extract_accounting_data():

    conn = psycopg2.connect(
        dbname=db_name,
        user=user,
        password=password,
        host= host,
        port=  5432
    )

    query = """
    SELECT
        am.id as invoice_id,
        am.amount_total,
        am.invoice_date,
        am.create_date,
        am.partner_id as vendor_id,
        rp.create_date as vendor_create_date
    FROM account_move am
    JOIN res_partner rp ON am.partner_id = rp.id
    WHERE am.move_type = 'in_invoice'
    """

    df = pd.read_sql(query, conn)
    conn.close()


    print("df:",df)

    return df
