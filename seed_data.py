"""
سكربت لمرة واحدة: يملأ قاعدة البيانات ببيانات تجريبية واقعية جاهزة
لالتقاط لقطات الشاشة، بدل الإدخال اليدوي المُمل عبر الواجهة.

آمن للتشغيل حتى لو كانت قاعدة بياناتك تحتوي بالفعل على بيانات
(من اختبارات سابقة عبر /docs مثلًا) - لا يفترض أي ترقيم معيّن،
بل يستخدم دائمًا الرقم الفعلي الذي تُرجعه كل دالة إضافة.

التشغيل (من جذر المشروع، بجانب main.py):
    python seed_data.py
"""

from models.database import initialize_database
from models.authors import add_author
from models.publishers import add_publisher
from models.customers import add_customer
from models.employees import add_employee
from models.book import add_book
from models.purchases import add_purchase
from models.sales import add_sale
from models.rentals import add_rental, return_rental
from models.damaged import add_damage


def main():
    initialize_database()

    print("جارٍ إضافة المؤلفين...")

    add_author("نجيب محفوظ", "Egyptian", "روائي مصري حائز على جائزة نوبل في الآداب.")
    add_author("غسان كنفاني", "Palestinian", "كاتب وروائي فلسطيني.")
    add_author("أحلام مستغانمي", "Algerian", "روائية جزائرية.")
    add_author("جبران خليل جبران", "Lebanese", "كاتب وشاعر وفنان لبناني.")
    add_author("J.K. Rowling", "British", "British author, best known for the Harry Potter series.")
    add_author("George Orwell", "British", "English novelist and essayist.")
    add_author("Gabriel García Márquez", "Colombian", "Colombian novelist, Nobel Prize laureate.")
    add_author("Haruki Murakami", "Japanese", "Japanese contemporary writer.")

    print("جارٍ إضافة الناشرين...")

    # نحتفظ بالرقم الفعلي المُرجَع من كل ناشر، لأننا سنحتاجه لاحقًا
    # في add_purchase (التي تطلب publisher_id رقمًا، وليس اسمًا).
    publisher_shorouk_id = add_publisher("دار الشروق", "info@dar-elshorouk.example", "0912345001", "القاهرة، مصر")
    publisher_adab_id = add_publisher("دار الآداب", "contact@dar-aladab.example", "0912345002", "بيروت، لبنان")
    publisher_penguin_id = add_publisher("Penguin Books", "contact@penguin.example", "0912345003", "London, UK")
    publisher_harper_id = add_publisher("HarperCollins", "contact@harpercollins.example", "0912345004", "New York, USA")

    print("جارٍ إضافة العملاء...")

    add_customer("أحمد الفزاني", "0917000001", "ahmed.f@example.com", "بنغازي، ليبيا")
    add_customer("سارة المبروك", "0917000002", "sara.m@example.com", "بنغازي، ليبيا")
    add_customer("محمد التريكي", "0917000003", "mohamed.t@example.com", "طرابلس، ليبيا")
    add_customer("Layla Hassan", "0917000004", "layla.h@example.com", "Tripoli, Libya")
    add_customer("Omar Saeed", "0917000005", "omar.s@example.com", "Benghazi, Libya")

    print("جارٍ إضافة الموظفين...")

    # نفس الأمر هنا - نحتفظ بالرقم الفعلي لاستخدامه في add_purchase.
    employee_mona_id = add_employee("منى نزار", "أمينة مكتبة", "0918000001", "بنغازي، ليبيا", "mona.n@example.com", "2024-01-15")
    employee_khaled_id = add_employee("خالد عبدالله", "محاسب", "0918000002", "بنغازي، ليبيا", "khaled.a@example.com", "2023-06-01")
    add_employee("Fatima Ali", "Cashier", "0918000003", "Tripoli, Libya", "fatima.a@example.com", "2024-03-10")
    add_employee("Yusuf Ibrahim", "Manager", "0918000004", "Benghazi, Libya", "yusuf.i@example.com", "2022-11-20")

    print("جارٍ إضافة الكتب...")

    # add_book تتطلب اسم المؤلف والناشر (نصًا)، لكنها تُرجع رقم
    # الكتاب نفسه - نحتفظ به لاستخدامه في add_purchase بالأسفل.
    book_awlad_id = add_book("أولاد حارتنا", "نجيب محفوظ", "دار الشروق", 25.0, "رواية مثيرة للجدل من روائع نجيب محفوظ.")
    book_rijal_id = add_book("رجال في الشمس", "غسان كنفاني", "دار الآداب", 18.5, "رواية قصيرة عن اللجوء الفلسطيني.")
    book_thakira_id = add_book("ذاكرة الجسد", "أحلام مستغانمي", "دار الآداب", 22.0, "رواية عن الحب والوطن.")
    book_nabi_id = add_book("النبي", "جبران خليل جبران", "دار الشروق", 15.0, "كتاب فلسفي شعري شهير.")
    book_hp_id = add_book("Harry Potter and the Philosopher's Stone", "J.K. Rowling", "Penguin Books", 30.0, "The first book in the Harry Potter series.")
    book_1984_id = add_book("1984", "George Orwell", "Penguin Books", 20.0, "A dystopian social science fiction novel.")
    book_solitude_id = add_book("One Hundred Years of Solitude", "Gabriel García Márquez", "HarperCollins", 28.0, "A landmark novel of magical realism.")
    book_norwegian_id = add_book("Norwegian Wood", "Haruki Murakami", "HarperCollins", 24.0, "A nostalgic story of loss and burgeoning sexuality.")

    print("جارٍ إضافة عمليات شراء لرفع المخزون...")

    purchases = [
        (book_awlad_id, publisher_shorouk_id, employee_mona_id, 15, "2024-02-01", 15.0),
        (book_rijal_id, publisher_adab_id, employee_mona_id, 20, "2024-02-02", 11.0),
        (book_thakira_id, publisher_adab_id, employee_mona_id, 18, "2024-02-03", 13.0),
        (book_nabi_id, publisher_shorouk_id, employee_mona_id, 25, "2024-02-04", 9.0),
        (book_hp_id, publisher_penguin_id, employee_khaled_id, 30, "2024-02-05", 18.0),
        (book_1984_id, publisher_penguin_id, employee_khaled_id, 22, "2024-02-06", 12.0),
        (book_solitude_id, publisher_harper_id, employee_khaled_id, 20, "2024-02-07", 17.0),
        (book_norwegian_id, publisher_harper_id, employee_khaled_id, 15, "2024-02-08", 14.5),
    ]

    for book_id, publisher_id, employee_id, quantity, date, price in purchases:
        add_purchase(book_id, publisher_id, employee_id, quantity, date, price)

    print("جارٍ إضافة عمليات بيع...")

    add_sale("أولاد حارتنا", "منى نزار", "أحمد الفزاني", 25.0, "2024-03-01", 3)
    add_sale("ذاكرة الجسد", "خالد عبدالله", "سارة المبروك", 22.0, "2024-03-02", 2)
    add_sale("1984", "Fatima Ali", "Layla Hassan", 20.0, "2024-03-03", 4)
    add_sale("Norwegian Wood", "Yusuf Ibrahim", "Omar Saeed", 24.0, "2024-03-04", 2)

    print("جارٍ إضافة عمليات إيجار (واحدة نشطة، وواحدة مكتملة)...")

    add_rental("النبي", "منى نزار", "محمد التريكي", "2024-03-05", "2024-03-19", 5.0, 1)

    completed_rental_id = add_rental(
        "One Hundred Years of Solitude", "خالد عبدالله", "Omar Saeed",
        "2024-02-20", "2024-03-05", 6.0, 1
    )

    if completed_rental_id:
        return_rental(completed_rental_id, "2024-03-04")

    print("جارٍ إضافة سجل كتاب تالف...")

    add_damage("رجال في الشمس", "Fatima Ali", "2024-03-06", "تلف بسبب انسكاب ماء", 1)

    print("\nتم ملء قاعدة البيانات بالبيانات التجريبية بنجاح.")
    print("افتحي البرنامج الآن (python main.py) لالتقاط لقطات الشاشة.")


if __name__ == "__main__":
    main()
