#!/usr/bin/env python

import pymysql

conn = pymysql.connect(host='localhost', user='root', passwd='', db='android')

cur = conn.cursor()
cur.execute("INSERT INTO fyp(hi) VALUES('bottle')")


conn.commit()
cur.close()
