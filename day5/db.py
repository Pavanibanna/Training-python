## Python <---------<DBModule>--------> Database
#
# 1. install db-specific python-module (ex: pip install oracledb)
# ---
# Developement steps:
# ---------------------
#   1. import <DB-Module>
#   2. <DB-Module>.connect(<db-connection params>) ->connection_object
#   3. connection_object.cursor() ->statement_object
#   4. statement_object.execute(SQL)
#   ..
#   5. connection_object.commit()
#   6. connection_object.close()
# --------------------------------------------------

import sqlite3
conn = sqlite3.connect('products.db')