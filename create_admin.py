"""
سكربت لمرة واحدة: إنشاء أول مستخدم لتسجيل الدخول إلى الـ API.

التشغيل (من جذر المشروع، تمامًا كما تُشغّلين uvicorn):
    python create_admin.py

لا يوجد نقطة اتصال عامة /register عمدًا - إنشاء المستخدمين هنا
إجراء إداري داخلي فقط، يُنفَّذ من قِبلك مباشرة على الخادم.
"""

from getpass import getpass

from models.database import initialize_database
from models.users import add_user, get_user_by_username
from api.auth import hash_password


def main():
    initialize_database()

    username = input("اسم المستخدم الجديد: ").strip()

    if get_user_by_username(username) is not None:
        print(f"يوجد مستخدم بهذا الاسم بالفعل: {username}")
        return

    # getpass تُخفي الكتابة أثناء إدخال كلمة المرور في الطرفية،
    # بخلاف input() العادية التي كنا نستخدمها سابقًا لأشياء أخرى.
    password = getpass("كلمة المرور: ")
    confirm_password = getpass("تأكيد كلمة المرور: ")

    if password != confirm_password:
        print("كلمتا المرور غير متطابقتين. حاولي مجددًا.")
        return

    add_user(username, hash_password(password))
    print(f"تم إنشاء المستخدم '{username}' بنجاح.")


if __name__ == "__main__":
    main()
