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
            "window_bg": "#D6E4EE",
            "glass_header_top": "#428BB5",
            "glass_header_bottom": "#185B88",
            "card_bg": "#EDF5FA",
            "card_border": "#9DBFD6",
            "text_dark": "#153243",
            "entry_bg": "#FFFFFF",
            "btn_normal": "#3887BE",
            "btn_hover": "#266896",
            "status_bg": "#C3D9E8",
        }

        self.master.configure(bg=self.PALETTE["window_bg"])

        self.style = ttk.Style()
        self._init_styles()
        self._build_header_glass()
        self._build_input_panel()
        self._build_data_table()
        self._build_action_bar()

        # فوکوس خودکار روی ورودی اول
        self.entry_fullname.focus_set()

    def _init_styles(self):
        """تنظیمات بصری المان‌های مدرن ttk"""
        self.style.theme_use("clam")

        # ظاهر هدر جدول
        self.style.configure(
            "Aero.Treeview.Heading",
            background="#D0E3F0",
            foreground=self.PALETTE["text_dark"],
            font=("Segoe UI", 9, "bold"),
            relief="raised",
        )

        # ظاهر ردیف‌های جدول
        self.style.configure(
            "Aero.Treeview",
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            foreground="#222222",
            rowheight=26,
            font=("Segoe UI", 9),
        )

        self.style.map(
            "Aero.Treeview",
            background=[("selected", "#2B7BB9")],
            foreground=[("selected", "#FFFFFF")],
        )

        # استایل نوار پیمایش
        self.style.configure("Vertical.TScrollbar", gripcount=0, background="#C5DBEC")

    def _build_header_glass(self):
        """ساخت نوار براق شیشه‌ای در هدر نرم‌افزار"""
        header_outer = tk.Frame(
            self.master,
            bg=self.PALETTE["glass_header_top"],
            height=60,
        )
        header_outer.pack(fill="x", side="top")

        # خط هایلایت نوری سفید (تداعی‌کننده انعکاس نور روی لبه‌ی شیشه)
        highlight_line = tk.Frame(header_outer, bg="#BCE2FF", height=1)
        highlight_line.pack(fill="x", side="top")

        lbl_title = tk.Label(
            header_outer,
            text="پایشگر سلامت و محاسبه شاخص توده بدنی",
            font=("Segoe UI", 12, "bold"),
            bg=self.PALETTE["glass_header_top"],
            fg="#FFFFFF",
        )
        lbl_title.pack(side="right", padx=20, pady=12)

        lbl_ver = tk.Label(
            header_outer,
            text="Aero Edition",
            font=("Segoe UI", 8),
            bg=self.PALETTE["glass_header_top"],
            fg="#DCEEFF",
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
            pady=10,
        )
        panel_container.pack(fill="x", padx=16, pady=12)

        panel_title = tk.Label(
            panel_container,
            text="مشخصات و ارزیابی فیزیکی",
            font=("Segoe UI", 10, "bold"),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"],
        )
        panel_title.grid(row=0, column=0, columnspan=7, sticky="e", pady=(0, 10))

        # نام دانش‌آموز
        lbl_name = tk.Label(
            panel_container,
            text="نام دانش‌آموز:",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"],
        )
        lbl_name.grid(row=1, column=0, sticky="e", padx=4, pady=4)

        self.entry_fullname = tk.Entry(
            panel_container,
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            justify="right",
        )
        self.entry_fullname.grid(row=1, column=1, padx=8, pady=4)

        # قد
        lbl_h = tk.Label(
            panel_container,
            text="قد (cm):",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"],
        )
        lbl_h.grid(row=1, column=2, sticky="e", padx=4, pady=4)

        self.entry_height = tk.Entry(
            panel_container,
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            justify="center",
        )
        self.entry_height.grid(row=1, column=3, padx=8, pady=4)

        # وزن
        lbl_w = tk.Label(
            panel_container,
            text="وزن (kg):",
            font=("Segoe UI", 9),
            bg=self.PALETTE["card_bg"],
            fg=self.PALETTE["text_dark"],
        )
        lbl_w.grid(row=1, column=4, sticky="e", padx=4, pady=4)

        self.entry_weight = tk.Entry(
            panel_container,
            bg=self.PALETTE["entry_bg"],
            relief="solid",
            bd=1,
            justify="center",
        )
        self.entry_weight.grid(row=1, column=5, padx=8, pady=4)

        # دکمه ثبت
        self.btn_submit = tk.Button(
            panel_container,
            text="محاسبه و درج رکورد",
            font=("Segoe UI", 9, "bold"),
            bg=self.PALETTE["btn_normal"],
            fg="#FFFFFF",
            activebackground=self.PALETTE["btn_hover"],
            activeforeground="#FFFFFF",
            relief="raised",
            padx=14,
            pady=4,
            cursor="hand2",
            command=self.process_and_save,
        )
        self.btn_submit.grid(row=1, column=6, padx=12, pady=4)

        # انتقال فوکوس با کلید Enter
        self.entry_fullname.bind("<Return>", lambda e: self.entry_height.focus_set())
        self.entry_height.bind("<Return>", lambda e: self.entry_weight.focus_set())
        self.entry_weight.bind("<Return>", lambda e: self.process_and_save())

    def _build_data_table(self):
        """بخش نمایش نتایج در قالب جدول داده"""
        table_container = tk.Frame(
            self.master,
            highlightbackground=self.PALETTE["card_border"],
            highlightthickness=1,
        )
        table_container.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        headers = ("fullname", "h_val", "w_val", "bmi_val", "health_status")
        self.data_grid = ttk.Treeview(
            table_container,
            columns=headers,
            show="headings",
            style="Aero.Treeview",
        )

        self.data_grid.heading("fullname", text="نام و نشان")
        self.data_grid.heading("h_val", text="قد (سانتی‌متر)")
        self.data_grid.heading("w_val", text="وزن (کیلوگرم)")
        self.data_grid.heading("bmi_val", text="شاخص BMI")
        self.data_grid.heading("health_status", text="ارزیابی وضعیت بدنی")

        self.data_grid.column("fullname", width=190, anchor="center")
        self.data_grid.column("h_val", width=110, anchor="center")
        self.data_grid.column("w_val", width=110, anchor="center")
        self.data_grid.column("bmi_val", width=110, anchor="center")
        self.data_grid.column("health_status", width=180, anchor="center")

        v_scroll = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.data_grid.yview,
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
            text="تعداد دانش‌آموزان ثبت‌شده: ۰",
            font=("Segoe UI", 9),
            bg=self.PALETTE["status_bg"],
            fg=self.PALETTE["text_dark"],
        )
        self.lbl_counter.pack(side="right", padx=15, pady=6)

        btn_delete = tk.Button(
            footer,
            text="حذف رکورد انتخابی",
            font=("Segoe UI", 8),
            bg="#D9534F",
            fg="#FFFFFF",
            relief="flat",
            padx=10,
            command=self.delete_selected,
        )
        btn_delete.pack(side="left", padx=15, pady=4)

    def calculate_bmi(self, height_cm, weight_kg):
        """محاسبه شاخص توده بدنی و وضعیت سلامت"""
        h_m = height_cm / 100.0
        bmi = weight_kg / (h_m ** 2)

        if bmi < 18.5:
            status = "کم‌وزن (Underweight)"
        elif 18.5 <= bmi < 25.0:
            status = "وزن طبیعی (Normal)"
        elif 25.0 <= bmi < 30.0:
            status = "اضافه‌وزن (Overweight)"
        else:
            status = "چاقی (Obese)"

        return round(bmi, 2), status

    def process_and_save(self):
        """اعتبارسنجی ورودی‌ها، محاسبه و درج در جدول"""
        name = self.entry_fullname.get().strip()
        h_str = self.entry_height.get().strip()
        w_str = self.entry_weight.get().strip()

        if not name or not h_str or not w_str:
            messagebox.showwarning("خطا در ورودی", "لطفاً تمامی فیلدها را پر کنید.")
            return

        try:
            height = float(h_str)
            weight = float(w_str)
            if height <= 0 or weight <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("خطا", "قد و وزن باید اعدادی مثبت و معتبر باشند.")
            return

        bmi, status = self.calculate_bmi(height, weight)

        record = {
            "name": name,
            "height": height,
            "weight": weight,
            "bmi": bmi,
            "status": status,
        }
        self.records_list.append(record)

        self.data_grid.insert(
            "",
            "end",
            values=(name, f"{height:.1f}", f"{weight:.1f}", f"{bmi:.2f}", status),
        )

        self.lbl_counter.configure(
            text=f"تعداد دانش‌آموزان ثبت‌شده: {len(self.records_list)}"
        )

        # پاک‌سازی کادرها برای ورودی بعدی
        self.entry_fullname.delete(0, tk.END)
        self.entry_height.delete(0, tk.END)
        self.entry_weight.delete(0, tk.END)
        self.entry_fullname.focus_set()

    def delete_selected(self):
        """حذف ردیف انتخاب‌شده از جدول"""
        selected_item = self.data_grid.selection()
        if not selected_item:
            messagebox.showinfo("راهنما", "ابتدا یک رکورد را از جدول انتخاب کنید.")
            return

        for item in selected_item:
            self.data_grid.delete(item)

        remaining = len(self.data_grid.get_children())
        self.lbl_counter.configure(text=f"تعداد دانش‌آموزان ثبت‌شده: {remaining}")


if __name__ == "__main__":
    root = tk.Tk()
    app = HealthMonitorApp(root)
    root.mainloop()
