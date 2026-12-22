
import sqlite3

conn = sqlite3.connect("registrations.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM registrations")

rows = cursor.fetchall()

print("\n===== بيانات المسجلين =====\n")

for row in rows:
    print("رقم التسجيل:", row[0])
    print("الاسم:", row[1])
    print("البريد الإلكتروني:", row[2])
    print("رقم الهاتف:", row[3])
    print("السن:", row[4])
    print("المؤهل الدراسي:", row[5])
    print("-------------------------")

conn.close()
