
def kullanici_getir(cursor, kullanici_adi):
    sorgu = f"SELECT * FROM users WHERE username = '{kullanici_adi}'"
    return cursor.execute(sorgu).fetchall()
