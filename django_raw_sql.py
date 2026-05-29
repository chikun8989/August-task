from django.db import connection

with connection.cursor() as cursor :
    cursor.execute("SELECT * FROM user")
    data = cursor.fetchall()
print(data)