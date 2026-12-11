import tkinter as tk
from tkinter import ttk, messagebox


class HealthMonitorApp:
    """
    سامانه هوشمند ثبت شاخص توده بدنی (BMI)
    طراحی‌شده با تم ویندوز ۷ (Aero Glass Theme)
    """

    def __init__(self, master):
        self.master = master
        self.master.title("Windows Health Monitor - سامانه سنجش سلامت")
        self.master.geometry("780x560")
        self.master.resizable(True, True)

        # مخزن ذخیره‌سازی رکوردها
        self.records_list = []

        # پالت رنگی اختصاصی ویندوز ۷ (Aero Blue / Slate)
        self.PALETTE = {
            "window_bg": "#D6E4EE",        # رنگ نقره‌ای-آبی ملایم پس‌زمینه
            "glass_header_top": "#428BB5", # گرادیان بالای شیشه
            "glass_header_bottom": "#185B88", # گرادیان پایین شیشه
            "card_bg": "#EDF5FA",          # پس‌زمینه پنل‌های اصلی
            "card_border": "#9DBFD6",      # رنگ حاشیه شیشه‌ای
            "text_dark": "#153243",        # سرمه‌ای تیره متن‌ها
            "entry_bg": "#FFFFFF",         # زمینه سفید کادرها
            "btn_normal": "#3887BE",       # آبی ویندوز ۷
            "btn_hover": "#266896",        # رنگ هاور دکمه
            "status_bg": "#C3D9E8",        # رنگ نوار ابزار پایین
        }

        self.master.configure(bg=self.PALETTE["window_bg"])

        self._init_styles()
        self._build_header_glass()
        self._build_input_panel()
        self._build_data_table()
        self._build_action_bar()

        # فوکوس خودکار روی ورودی اول
        self.entry_fullname.focus_set()

    def _init_styles(self):
        """تنظیمات بصری المان‌های مدرن ttk"""
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # ظاهر هدر جدول
        self.style.configure(
            "Aero.Treeview.Heading",
            background="#D0E3F0",
            foreground=self.PALETTE["text_dark"],
            font=("Segoe UI", 9, "bold"),
            relief="raised",
            padding=5
        )
        # ظاهر ردیف‌های جدول
        self.style.configure(
            "Aero.Treeview",
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            foreground="#222222",
            rowheight=26,
            font=("Segoe UI", 9),
            borderwidth=1
        )
        self.style.map(
            "Aero.Treeview",
            background=[("selected", "#5698C4")],
            foreground=[("selected", "#FFFFFF")]
        )

        # استایل نوار پیمایش
        self.style.configure("Vertical.TScrollbar", gripcount=0, background="#C5DBEC")

    def _build_header_glass(self):
        """ساخت نوار براق شیشه‌ای در هدر نرم‌افزار"""
        header_outer = tk.Frame(
            self.master,
            bg=self.PALETTE["glass_header_top"],
            height=60,
            bd=0
        )
        header_outer.pack(fill="x", side="top")

        # خط هایلایت نوری سفید (تداعی‌کننده انعکاس نور روی لبه‌ی شیشه)
        highlight_line = tk.Frame(header_outer, bg="#BCE2FF", height=1)
        highlight_line.pack(fill="x", side="top")

        lbl_title = tk.Label(
            header_outer,
            text="پایشگر سلامت و محاسبه شاخص توده بدنی ",
            font=("Segoe UI", 12, "bold"),
            bg=self.PALETTE["glass_header_top"],
            fg="#FFFFFF"
        )
        lbl_title.pack(side="right", padx=20, pady=12)

        lbl_ver = tk.Label(
            header_outer,
            text="",
            font=("Segoe UI", 8),
            bg=self.PALETTE["glass_header_top"],
            fg="#DCEEFF"
        )
        lbl_ver.pack(side="left", padx=20, pady=14)

    def _build_input_panel(self):
        """پنل شیشه‌ای ورود مشخصات دانش‌آموز"""
        panel_container = tk.Frame(
            self.master,
            bg=self.PALETTE["card_bg"],
            highlightbackground=self.PALETTE["card_border"],
            highlightthickness=1,
            padx=15,
            pady=12
        )
        panel_container.pack(fill="x", padx=16, pady=12)

        # عنوان پنل ورودی
        panel_title = tk.Label(
            panel_container,
            text=" مشخصات و ارزیابی فیزیکی",
            font=("Segoe UI", 10, "bold"),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"]
        )
        panel_title.grid(row=0, column=0, columnspan=6, sticky="w", pady=(0, 10))

        # برچسب و ورودی نام
        lbl_name = tk.Label(
            panel_container,
            text="نام دانش‌آموز:",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"]
        )
        lbl_name.grid(row=1, column=0, sticky="w", padx=4, pady=4)

        self.entry_fullname = tk.Entry(
            panel_container,
            font=("Segoe UI", 9),
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            width=20
        )
        self.entry_fullname.grid(row=1, column=1, padx=8, pady=4)

        # برچسب و ورودی قد
        lbl_h = tk.Label(
            panel_container,
            text="قد (cm):",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"]
        )
        lbl_h.grid(row=1, column=2, sticky="w", padx=4, pady=4)

        self.entry_height = tk.Entry(
            panel_container,
            font=("Segoe UI", 9),
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            width=10
        )
        self.entry_height.grid(row=1, column=3, padx=8, pady=4)

        # برچسب و ورودی وزن
        lbl_w = tk.Label(
            panel_container,
            text="وزن (kg):",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"]
        )
        lbl_w.grid(row=1, column=4, sticky="w", padx=4, pady=4)

        self.entry_weight = tk.Entry(
            panel_container,
            font=("Segoe UI", 9),
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            width=10
        )
        self.entry_weight.grid(row=1, column=5, padx=8, pady=4)

        # دکمه با ظاهر شیشه‌ای ویندوز ۷
        self.btn_submit = tk.Button(
            panel_container,
            text="محاسبه و درج رکورد",
            font=("Segoe UI", 9, "bold"),
            bg=self.PALETTE["btn_normal"],
            fg="#FFFFFF",
            activebackground=self.PALETTE["btn_hover"],
            activeforeground="#FFFFFF",
            relief="raised",
            bd=1,
            padx=14,
            pady=4,
            cursor="hand2",
            command=self.process_and_save
        )
        self.btn_submit.grid(row=1, column=6, padx=12, pady=4)

        # افکت هوشمند: زدن اینتر در فرم عمل ثبت را انجام دهد
        self.entry_fullname.bind("<Return>", lambda e: self.entry_height.focus_set())
        self.entry_height.bind("<Return>", lambda e: self.entry_weight.focus_set())
        self.entry_weight.bind("<Return>", lambda e: self.process_and_save())

    def _build_data_table(self):
        """بخش نمایش نتایج در قالب جدول داده"""
        table_container = tk.Frame(
            self.master,
            bg=self.PALETTE["card_bg"],
            highlightbackground=self.PALETTE["card_border"],
            highlightthickness=1
        )
        table_container.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        headers = ("fullname", "h_val", "w_val", "bmi_val", "health_status")
        self.data_grid = ttk.Treeview(
            table_container,
            columns=headers,
            show="headings",
            style="Aero.Treeview"
        )

        # تعریف تیترها
        self.data_grid.heading("fullname", text="نام و نشان")
        self.data_grid.heading("h_val", text="قد (سانتی‌متر)")
        self.data_grid.heading("w_val", text="وزن (کیلوگرم)")
        self.data_grid.heading("bmi_val", text="شاخص BMI")
        self.data_grid.heading("health_status", text="ارزیابی وضعیت بدنی")

        # تنظیم ستون‌ها
        self.data_grid.column("fullname", width=190, anchor="center")
        self.data_grid.column("h_val", width=110, anchor="center")
        self.data_grid.column("w_val", width=110, anchor="center")
        self.data_grid.column("bmi_val", width=110, anchor="center")
        self.data_grid.column("health_status", width=180, anchor="center")

        v_scroll = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.data_grid.yview,
            style="Vertical.TScrollbar"
        )
        self.data_grid.configure(yscrollcommand=v_scroll.set)

        self.data_grid.pack(side="left", fill="both", expand=True, padx=2, pady=2)
        v_scroll.pack(side="right", fill="y", pady=2)

    def _build_action_bar(self):
        """نوار وضعیت پایین پنجره به همراه دکمه‌های مدیریتی"""
        footer = tk.Frame(self.master, bg=self.PALETTE["status_bg"], height=35)
        footer.pack(fill="x", side="bottom")

        self.lbl_counter = tk.Label(
            footer,
            text="تعداد دانش‌آموزان ارزیابی‌شده: ۰",
            font=("Segoe UI", 9),
            bg=self.PALETTE["status_bg"],
            fg=self.PALETTE["text_dark"]
        )
        self.lbl_counter.pack(side="right", padx=15, pady=6)

        # دکمه حذف ردیف انتخاب‌شده (ویژگی امتیازی)
        btn_del = tk.Button(
            footer,
            text="حذف سطر انتخابی",
            font=("Segoe UI", 8),
            bg="#DDEAF2",
            fg="#731C1C",
            relief="groove",
            bd=1,
            cursor="hand2",
            command=self.delete_selected_record
        )
        btn_del.pack(side="left", padx=10, pady=4)

    # --- متدهای محاسباتی و اعتبارسنجی ---

    @staticmethod
    def compute_bmi(height_val, weight_val):
        """محاسبه ریاضی شاخص BMI"""
        if height_val <= 0 or weight_val <= 0:
            raise ValueError("قد و وزن باید ارقام مثبت باشند.")
        meter_unit = height_val / 100.0
        return weight_val / (meter_unit ** 2)

    @staticmethod
    def classify_status(score):
        """تطبیق عدد BMI با استانداردهای سلامت جهانی"""
        if score < 18.5:
            return "کمبود وزن (Underweight)"
        elif 18.5 <= score <= 24.9:
            return "وزن متناسب و نرمال"
        elif 25.0 <= score <= 29.9:
            return "اضافه‌وزن خفیف"
        else:
            return "چاقی مفرط (نیازمند رژیم)"

    def process_and_save(self):
        """دریافت، بررسی اعتبار و درج اطلاعات جدید"""
        st_name = self.entry_fullname.get().strip()
        raw_h = self.entry_height.get().strip()
        raw_w = self.entry_weight.get().strip()

        if not st_name:
            messagebox.showwarning("نقص اطلاعات", "وارد کردن نام دانش‌آموز الزامی است.")
            self.entry_fullname.focus_set()
            return

        try:
            val_h = float(raw_h)
            val_w = float(raw_w)
        except ValueError:
            messagebox.showerror("خطای فرمت داده", "لطفاً برای قد و وزن از مقادیر عددی استفاده کنید.")
            return

        try:
            computed_bmi = self.compute_bmi(val_h, val_w)
        except ValueError as err_msg:
            messagebox.showerror("خطای بازه مجاز", str(err_msg))
            return

        status_text = self.classify_status(computed_bmi)

        # ایجاد بسته داده و ذخیره در آرایه
        record = {
            "name": st_name,
            "height": val_h,
            "weight": val_w,
            "bmi": round(computed_bmi, 2),
            "status": status_text
        }
        self.records_list.append(record)

        # درج مستقیم در سطر جدول
        self.data_grid.insert("", "end", values=(
            record["name"],
            f"{record['height']:.1f}",
            f"{record['weight']:.1f}",
            f"{record['bmi']:.2f}",
            record["status"]
        ))

        # به‌روزرسانی نوار وضعیت
        self.lbl_counter.config(text=f"تعداد دانش‌آموزان ارزیابی‌شده: {len(self.records_list)}")

        # بازنشانی فیلدها برای ورودی بعدی
        self.entry_fullname.delete(0, tk.END)
        self.entry_height.delete(0, tk.END)
        self.entry_weight.delete(0, tk.END)
        self.entry_fullname.focus_set()

    def delete_selected_record(self):
        """حذف ردیف انتخاب شده از جدول"""
        selected_item = self.data_grid.selection()
        if not selected_item:
            messagebox.showinfo("راهنما", "ابتدا یک سطر از جدول را با کلیک انتخاب کنید.")
            return

        for item in selected_item:
            self.data_grid.delete(item)

        # به‌روزرسانی شمارنده سطرهای باقیمانده
        current_rows = len(self.data_grid.get_children())
        self.lbl_counter.config(text=f"تعداد دانش‌آموزان ارزیابی‌شده: {current_rows}")


if __name__ == "__main__":
    root_window = tk.Tk()
    app = HealthMonitorApp(root_window)
    root_window.mainloop()
