import pandas as pd

# قراءة الملف: نفصل الأعمدة حسب تاب أو أكثر من مسافة
df = pd.read_csv("members.txt", sep=r'\s{2,}|\t', engine='python', header=0)

# إنشاء ملف HTML
html_content = """<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<title>قائمة الأعضاء</title>
<style>
body { font-family: Arial, sans-serif; direction: rtl; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #333; padding: 8px; text-align: center; }
th { background-color: #f2f2f2; }
tr:nth-child(even) { background-color: #f9f9f9; }
h1 { text-align: center; }
</style>
</head>
<body>
<h1>قائمة الأعضاء</h1>
<table>
<tr>
<th>الاسم الكامل</th>
<th>الإيميل</th>
<th>الهاتف</th>
<th>العنوان</th>
<th>تاريخ الانضمام</th>
<th>المهارات</th>
<th>الاهتمامات</th>
<th>حالة الاشتراك</th>
</tr>
"""

# إضافة الصفوف
for index, row in df.iterrows():
    html_content += f"""<tr>
<td>{row['full_name']}</td>
<td>{row['email']}</td>
<td>{row['phone']}</td>
<td>{row['address']}</td>
<td>{row['join_date']}</td>
<td>{row['skills']}</td>
<td>{row['interests']}</td>
<td>{row['subscription_status']}</td>
</tr>
"""

# إغلاق الجدول والصفحة
html_content += """</table>
</body>
</html>"""

# حفظ الملف
with open("MEMBERS.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("✅ تم إنشاء الملف: MEMBERS.html")
