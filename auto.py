 # كود الأتمتة النهائي والمطابق لكود موقعكِ الفعلي
with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# الرابط القديم الموجود في موقعكِ حالياً
old_link = 'https://wa.me'

# الرابط الجديد المضاف إليه الرسالة التلقائية الذكية
new_link = 'https://wa.me?text=مرحباً%20حسام%20أريد%20البدء%20في%20مشروع%20جديد'

# تنفيذ الاستبدال التلقائي
if old_link in html_content:
    updated_content = html_content.replace(old_link, new_link)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(updated_content)
    print("تمت الأتمتة بنجاح! تم تحديث زر تواصل معي بالرسالة التلقائية.")
else:
    print("تم التحديث مسبقاً أو الرابط يحتاج مطابقة دقيقة.")