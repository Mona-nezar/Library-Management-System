import sqlite3
from tkinter import ttk, messagebox
import tkinter as tk

from models.authors import (
    add_author,
    get_all_authors,
    update_author,
    delete_author,
    search_authors,
    get_author_by_id
)

from translations import t, t_en


class AuthorsView:

    def __init__(self, parent):
        """Initialize the authors view and display the authors table."""

        # قائمة "مفاتيح" الجنسيات، وليست النصوص المعروضة مباشرة - كل
        # مفتاح يقابل ترجمة "nat_<key>" في translations.py بلغتين.
        # هذا يحل مشكلتين كانتا موجودتين معًا: (1) القائمة السابقة
        # كانت إنجليزية ثابتة لا تُترجم للعربية إطلاقًا، (2) كانت
        # تنقصها جنسيات كثيرة (كل الدول العربية تقريبًا عدا القليل).
        self.NATIONALITY_KEYS = [
            "afghan", "albanian", "algerian", "american", "argentinian",
            "armenian", "australian", "austrian", "azerbaijani", "bahraini",
            "bangladeshi", "belarusian", "belgian", "bolivian", "bosnian",
            "brazilian", "british", "bulgarian", "canadian", "chilean",
            "chinese", "colombian", "comorian", "costa_rican", "croatian",
            "cuban", "cypriot", "czech", "danish", "djiboutian",
            "dominican", "dutch", "ecuadorian", "egyptian", "emirati",
            "estonian", "ethiopian", "filipino", "finnish", "french",
            "georgian", "german", "ghanaian", "greek", "guatemalan",
            "haitian", "honduran", "hungarian", "icelandic", "indian",
            "indonesian", "iranian", "iraqi", "irish", "israeli",
            "italian", "jamaican", "japanese", "jordanian", "kazakh",
            "kenyan", "kuwaiti", "latvian", "lebanese", "libyan",
            "lithuanian", "luxembourgish", "macedonian", "malaysian",
            "maltese", "mauritanian", "mexican", "moldovan", "mongolian",
            "montenegrin", "moroccan", "nepali", "new_zealander",
            "nicaraguan", "nigerian", "norwegian", "omani", "pakistani",
            "palestinian", "panamanian", "paraguayan", "peruvian",
            "polish", "portuguese", "qatari", "romanian", "russian",
            "salvadoran", "saudi", "scottish", "serbian", "singaporean",
            "slovak", "slovenian", "somali", "south_african",
            "south_korean", "spanish", "sri_lankan", "sudanese",
            "swedish", "swiss", "syrian", "thai", "tunisian", "turkish",
            "ukrainian", "uruguayan", "uzbek", "venezuelan", "vietnamese",
            "welsh", "yemeni"
        ]

        self.parent = parent
        self.selected_author_id = None

        self.create_layout()
        self.show_authors_table()

    # =====================================================
    # Nationality translation helpers
    # =====================================================
    # ثلاث دوال صغيرة تُستخدم في كل مكان تظهر فيه الجنسية: القائمة
    # المنسدلة، جدولا العرض والبحث. القاعدة الثابتة في كل المشروع:
    # التخزين في قاعدة البيانات إنجليزي دائمًا (راجعي save_author)،
    # والعرض للمستخدم مُترجَم حسب لغة الواجهة الحالية دائمًا.

    def nationality_display(self, english_value):
        """تحويل قيمة إنجليزية مخزَّنة إلى نصها المُترجَم للعرض."""

        for key in self.NATIONALITY_KEYS:
            if t_en(f"nat_{key}") == english_value:
                return t(f"nat_{key}")

        # قيمة غير معروفة (مثلًا بيانات قديمة جدًا) - نعرضها كما هي
        # بدل تعطّل الواجهة.
        return english_value

    def nationality_english(self, display_value):
        """تحويل النص المعروض حاليًا (بأي لغة) إلى صيغته الإنجليزية
        الثابتة، للتخزين في قاعدة البيانات.
        """

        for key in self.NATIONALITY_KEYS:
            if t(f"nat_{key}") == display_value:
                return t_en(f"nat_{key}")

        return display_value

    # =====================================================
    # Layout
    # =====================================================

    def create_layout(self):
        """Create the main layout of the authors view."""

        self.main_frame = ttk.Frame(
            self.parent
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        self.header_frame = ttk.Frame(
            self.main_frame
        )

        self.header_frame.pack(
            fill="x"
        )

        self.title_label = ttk.Label(
            self.header_frame,
            text=t("authors"),
            style="Title.TLabel"
        )

        self.title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.separator = ttk.Frame(
            self.main_frame,
            height=1,
            style="Separator.TFrame"
        )

        self.separator.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        self.toolbar_frame = ttk.Frame(
            self.main_frame
        )

        self.toolbar_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        self.add_button = ttk.Button(
            self.toolbar_frame,
            text=t("add_author"),
            command=self.show_add_author_form
        )

        self.add_button.pack(
            side="left",
            padx=10
        )

        self.edit_button = ttk.Button(
            self.toolbar_frame,
            text=t("edit"),
            command=self.show_edit_author_form
        )

        self.edit_button.pack(
            side="left",
            padx=10
        )

        self.delete_button = ttk.Button(
            self.toolbar_frame,
            text=t("delete"),
            command=self.delete_selected_author
        )

        self.delete_button.pack(
            side="left",
            padx=10
        )

        self.search_button = ttk.Button(
            self.toolbar_frame,
            text=t("search"),
            command=self.show_search_page
        )

        self.search_button.pack(
            side="left",
            padx=10
        )

        self.content_frame = ttk.Frame(
            self.main_frame
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

    # =====================================================
    # Content
    # =====================================================

    def clear_content(self):
        """Remove all widgets from the content area."""

        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # =====================================================
    # Authors Table
    # =====================================================

    def show_authors_table(self):
        """Display all authors in the authors table."""

        # نعيد تصفير التحديد دائمًا هنا: هذه هي نقطة العودة الوحيدة
        # لكل المسارات (حفظ، حذف، إلغاء، عودة من البحث)، فتصفيرها هنا
        # يضمن عدم بقاء تحديد قديم "شبح" غير ظاهر في الجدول الجديد.
        self.selected_author_id = None

        self.clear_content()

        authors = get_all_authors()

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True
        )

        self.authors_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "id",
                "name",
                "nationality"
            ),
            show="headings"
        )

        self.authors_table.heading(
            "id",
            text="ID"
        )

        self.authors_table.heading(
            "name",
            text=t("name")
        )

        self.authors_table.heading(
            "nationality",
            text=t("nationality")
        )

        self.authors_table.column(
            "id",
            width=20,
            anchor="center"
        )

        self.authors_table.column(
            "name",
            width=300,
            anchor="w"
        )

        self.authors_table.column(
            "nationality",
            width=300,
            anchor="w"
        )

        self.vertical_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.authors_table.yview
        )

        self.authors_table.configure(
            yscrollcommand=self.vertical_scrollbar.set
        )

        self.authors_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        for author in authors:

            # author[2] هي الجنسية كما هي مخزَّنة (إنجليزية ثابتة) -
            # نستبدلها بنسختها المُترجَمة فقط في العرض، دون تعديل
            # البيانات الفعلية في قاعدة البيانات.
            translated_row = (
                author[0],
                author[1],
                self.nationality_display(author[2])
            )

            self.authors_table.insert(
                "",
                "end",
                values=translated_row
            )

        self.authors_table.bind(
            "<<TreeviewSelect>>",
            self.select_author
        )

    # =====================================================
    # Add / Edit Form
    # =====================================================

    def show_add_author_form(self, edit_mode=False):
        """Display the form for adding or editing an author."""

        self.clear_content()

        if not edit_mode:
            self.selected_author_id = None

        self.form_frame = ttk.Frame(
            self.content_frame
        )

        self.form_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.form_title = ttk.Label(
            self.form_frame,
            text=t("add_new_author"),
            style="FormTitle.TLabel"
        )

        self.form_title.pack(
            anchor="w",
            pady=(0, 20)
        )

        self.fields_frame = ttk.Frame(
            self.form_frame
        )

        self.fields_frame.pack(
            fill="x",
            pady=(10, 20)
        )

        # -------------------------------------------------
        # Name
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("name")
        )

        self.name_entry = self.create_entry(
            self.fields_frame
        )

        self.name_entry.focus()

        # -------------------------------------------------
        # Nationality
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("nationality")
        )

        self.nationality_combobox = ttk.Combobox(
            self.fields_frame,
            width=37,
            state="readonly"
        )

        # نبني قائمة العرض من الترجمات الحالية في كل مرة تُفتح فيها
        # الشاشة - إن غيّر المستخدم اللغة من الإعدادات، ستظهر القائمة
        # هنا بالفعل باللغة الجديدة عند العودة لهذه الشاشة.
        self.nationality_combobox["values"] = [
            t(f"nat_{key}") for key in self.NATIONALITY_KEYS
        ]

        self.nationality_combobox.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        # -------------------------------------------------
        # About
        # -------------------------------------------------

        self.create_label(
            self.fields_frame,
            t("about")
        )

        self.about_text = tk.Text(
            self.fields_frame,
            height=5,
            font=("arial", 12)
        )

        self.about_text.pack(
            fill="x",
            pady=(5, 15)
        )

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        self.buttons_frame = ttk.Frame(
            self.form_frame
        )

        self.buttons_frame.pack(
            fill="x",
            pady=20
        )

        self.save_button = ttk.Button(
            self.buttons_frame,
            text=t("save"),
            width=12,
            command=self.save_author
        )

        self.save_button.pack(
            side="right",
            padx=5
        )

        self.cancel_button = ttk.Button(
            self.buttons_frame,
            text=t("cancel"),
            width=12,
            command=self.show_authors_table
        )

        self.cancel_button.pack(
            side="right",
            padx=5
        )

    # =====================================================
    # Edit Author
    # =====================================================

    def show_edit_author_form(self):
        """Display the selected author data in the edit form."""

        if self.selected_author_id is None:

            messagebox.showwarning(
                t("edit_author"),
                t("please_select_author")
            )

            return

        author = get_author_by_id(
            self.selected_author_id
        )

        if author is None:

            self.selected_author_id = None

            messagebox.showwarning(
                t("edit_author"),
                t("please_select_author")
            )

            return

        self.show_add_author_form(
            edit_mode=True
        )

        self.form_title.config(
            text=t("edit_author")
        )

        self.name_entry.insert(
            0,
            author[1]
        )

        self.nationality_combobox.set(
            self.nationality_display(author[2])
        )

        self.about_text.insert(
            "1.0",
            author[3] or ""
        )

    # =====================================================
    # Search Page
    # =====================================================

    def show_search_page(self):
        """Display the author search page."""

        self.clear_content()

        search_name = ttk.Label(
            self.content_frame,
            text=t("search_author"),
            style="FormTitle.TLabel"
        )

        search_name.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.search_entry = ttk.Entry(
            self.content_frame,
            width=40
        )

        self.search_entry.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

        find_button = ttk.Button(
            self.content_frame,
            text=t("search"),
            command=self.search_authors
        )

        find_button.pack(
            anchor="w",
            padx=20
        )

        self.table_frame = ttk.Frame(
            self.content_frame
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.search_table = ttk.Treeview(
            self.table_frame,
            columns=(
                "ID",
                "Name",
                "Nationality"
            ),
            show="headings"
        )

        self.search_table.heading(
            "ID",
            text="ID"
        )

        self.search_table.heading(
            "Name",
            text=t("name")
        )

        self.search_table.heading(
            "Nationality",
            text=t("nationality")
        )

        self.search_table.column(
            "ID",
            width=10,
            anchor="center"
        )

        self.search_table.column(
            "Name",
            width=300,
            anchor="w"
        )

        self.search_table.column(
            "Nationality",
            width=200,
            anchor="w"
        )

        self.search_scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            style="Custom.Vertical.TScrollbar",
            command=self.search_table.yview
        )

        self.search_table.configure(
            yscrollcommand=self.search_scrollbar.set
        )

        self.search_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.search_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.search_table.bind(
            "<<TreeviewSelect>>",
            self.select_author
        )

        self.bottom_frame = ttk.Frame(
            self.content_frame
        )

        self.bottom_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        cancel_button = ttk.Button(
            self.bottom_frame,
            text=t("cancel"),
            command=self.show_authors_table
        )

        cancel_button.pack(
            side="right"
        )

    # =====================================================
    # Save Author
    # =====================================================

    def save_author(self):
        """Validate and save the current author data."""

        name = self.name_entry.get().strip()

        nationality = self.nationality_english(
            self.nationality_combobox.get().strip()
        )

        about = self.about_text.get(
            "1.0",
            "end"
        ).strip()

        if name == "":

            messagebox.showwarning(
                t("warning"),
                t("enter_author_name")
            )

            return

        if nationality == "":

            messagebox.showwarning(
                t("warning"),
                t("select_nationality")
            )

            return

        if self.selected_author_id is None:

            add_author(
                name,
                nationality,
                about
            )

            messagebox.showinfo(
                t("success"),
                t("author_added")
            )

        else:

            update_author(
                self.selected_author_id,
                name,
                nationality,
                about
            )

            messagebox.showinfo(
                t("success"),
                t("author_updated")
            )

        self.selected_author_id = None

        self.show_authors_table()

    # =====================================================
    # Select Author
    # =====================================================

    def select_author(self, event):
        """Store the ID of the selected author."""

        # نستخدم event.widget بدل الإشارة الثابتة لجدول واحد، لأن هذه
        # الدالة أصبحت مربوطة بكل من الجدول الرئيسي وجدول نتائج البحث.
        selected = event.widget.selection()

        if selected:

            item = event.widget.item(
                selected[0]
            )

            values = item["values"]

            self.selected_author_id = values[0]

    # =====================================================
    # Delete Author
    # =====================================================

    def delete_selected_author(self):
        """Delete the selected author after confirmation."""

        if self.selected_author_id is None:
            return

        answer = messagebox.askyesno(
            t("delete_author"),
            t("confirm_delete_author")
        )

        if answer:

            try:
                delete_author(
                    self.selected_author_id
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    t("delete_author"),
                    t("author_has_books_cannot_delete")
                )

                return

            self.selected_author_id = None

            self.show_authors_table()

    # =====================================================
    # Search Author
    # =====================================================

    def search_authors(self):
        """Search for authors by name and display the results."""

        name = self.search_entry.get().strip()

        if name == "":

            messagebox.showwarning(
                t("search"),
                t("enter_author_name")
            )

            return

        authors = search_authors(name)

        for item in self.search_table.get_children():

            self.search_table.delete(item)

        for author in authors:

            translated_row = (
                author[0],
                author[1],
                self.nationality_display(author[2])
            )

            self.search_table.insert(
                "",
                "end",
                values=translated_row
            )

    # =====================================================
    # Helper Functions
    # =====================================================

    def create_label(self, parent, text):
        """Create and return a styled form label."""

        label = ttk.Label(
            parent,
            text=text,
            style="Field.TLabel"
        )

        label.pack(
            anchor="w",
            padx=20,
            pady=(10, 5)
        )

        return label

    def create_entry(self, parent):
        """Create and return a form entry field."""

        entry = ttk.Entry(
            parent,
            width=40
        )

        entry.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        return entry
