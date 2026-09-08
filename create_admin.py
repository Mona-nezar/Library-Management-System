"""
One-time script to create the first API login user.

Run from the project root:
    python create_admin.py

There is no public /register endpoint by design - creating users is
an internal admin action performed directly on the server.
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

    password = getpass("كلمة المرور: ")
    confirm_password = getpass("تأكيد كلمة المرور: ")

    if password != confirm_password:
        print("كلمتا المرور غير متطابقتين. حاولي مجددًا.")
        return

    add_user(username, hash_password(password))
    print(f"تم إنشاء المستخدم '{username}' بنجاح.")


if __name__ == "__main__":
    main()
