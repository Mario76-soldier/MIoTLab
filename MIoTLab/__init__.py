import pymysql
pymysql.install_as_MySQLdb()

# Set MySQLdb version to satisfy Django 6.0+ requirements
import MySQLdb
MySQLdb.version_info = (2, 2, 1, "final", 0)
MySQLdb.__version__ = "2.2.1"
