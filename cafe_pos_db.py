# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 21:11:33 2025

@author: ERICK
"""

import sqlite3
from datetime import datetime

conn = sqlite3.connect("cafe_pos.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    qty INTEGER,
    price REAL,
    total REAL,
    timestamp TEXT
)
''')
conn.commit()
conn.close()
