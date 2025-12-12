import tkinter as tk
from tkinter import messagebox

def is_number(v):
    return v.isdigit()

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Seçimi")
        self.data = []

        main = tk.Frame(root, padx=20, pady=20)
        main.pack()

        tk.Label(main, text="Sistem Seçin", font=("Arial", 16)).pack(pady=10)

        tk.Button(main, text="Xestexana", width=25, command=self.hospital_page).pack(pady=5)
        tk.Button(main, text="Turbo.az", width=25, command=self.turbo_page).pack(pady=5)
        tk.Button(main, text="Olivya", width=25, command=self.olivya_page).pack(pady=5)
        tk.Button(main, text="Admin Panel", width=25, command=self.admin_panel).pack(pady=15)

    def hospital_page(self):
        self.new_window("Xestexana Qeydiyyat",
                        ["Ad", "Soyad", "Yas", "Nomre", "Xestelik"],
                        ["Yas", "Nomre"], system="Xestexana")

    def turbo_page(self):
        self.new_window("Turbo.az Qeydiyyat",
                        ["Ad", "Ili", "Nomre", "Masin Nomresi", "Qiymeti"],
                        ["Ili", "Nomre", "Qiymeti"], system="Turbo.az")

    def olivya_page(self):
        self.new_window("Olivya Qeydiyyat",
                        ["Ad", "Marka", "Nomre", "Novleri", "Qiymeti", "Yas"],
                        ["Nomre", "Qiymeti", "Yas"], system="Olivya", olivya_age=True)

    def new_window(self, title, fields, numeric_fields=None, system="", olivya_age=False):
        if numeric_fields is None:
            numeric_fields = []

        win = tk.Toplevel(self.root)
        win.title(title)

        entries = {}
        for f in fields:
            row = tk.Frame(win)
            row.pack(fill="x", pady=3, padx=10)
            tk.Label(row, text=f, width=18, anchor="w").pack(side="left")
            ent = tk.Entry(row, width=25)
            ent.pack(side="left")
            entries[f] = ent

        def save():
            record = {"system": system}
            for f in fields:
                v = entries[f].get().strip()
                if v == "":
                    messagebox.showerror("Xeta", f"{f} bos ola bilmez!")
                    return
                if f in numeric_fields and not is_number(v):
                    messagebox.showerror("Xeta", f"{f} reqem olmalidir!")
                    return
                record[f] = v
            if olivya_age and int(record["Yas"]) < 18:
                messagebox.showerror("Xeta", "Olivya ucun yas minimum 18 olmalidir!")
                return
            self.data.append(record)
            messagebox.showinfo("OK", "Melumat elave olundu!")
            win.destroy()

        tk.Button(win, text="Yadda Saxla", width=20, command=save).pack(pady=10)

    def admin_panel(self):
        win = tk.Toplevel(self.root)
        win.title("Admin Panel")

        listbox = tk.Listbox(win, width=60, height=15)
        listbox.pack(padx=10, pady=10)

        def refresh():
            listbox.delete(0, tk.END)
            for i, u in enumerate(self.data):
                sys = u.get("system", "")
                if sys == "Xestexana":
                    disp = f"{i+1}. [{sys}] {u['Ad']} {u['Soyad']} Yas:{u['Yas']} Nomre:{u['Nomre']} Xestelik:{u['Xestelik']}"
                elif sys == "Turbo.az":
                    disp = f"{i+1}. [{sys}] {u['Ad']} Ili:{u['Ili']} Nomre:{u['Nomre']} Masin:{u['Masin Nomresi']} Qiymet:{u['Qiymeti']}"
                elif sys == "Olivya":
                    disp = f"{i+1}. [{sys}] {u['Ad']} Marka:{u['Marka']} Nomre:{u['Nomre']} Nov:{u['Novleri']} Qiymet:{u['Qiymeti']} Yas:{u['Yas']}"
                else:
                    disp = f"{i+1}. [Unknown] {u}"
                listbox.insert(tk.END, disp)

        refresh()

        def edit_user():
            sel = listbox.curselection()
            if not sel: return
            idx = sel[0]
            user = self.data[idx]

            ed = tk.Toplevel(win)
            ed.title("Melumat Deyisdir")
            entries = {}
            for k, v in user.items():
                if k == "system": continue
                row = tk.Frame(ed)
                row.pack(fill="x", pady=3, padx=10)
                tk.Label(row, text=k, width=18, anchor="w").pack(side="left")
                ent = tk.Entry(row, width=25)
                ent.insert(0, v)
                ent.pack(side="left")
                entries[k] = ent

            def save_edit():
                for key, ent in entries.items():
                    val = ent.get().strip()
                    if val == "":
                        messagebox.showerror("Xeta", f"{key} bos ola bilmez!")
                        return
                    if key in ["Yas","Nomre","Qiymeti","Ili"] and not is_number(val):
                        messagebox.showerror("Xeta", f"{key} reqem olmalidir!")
                        return
                    user[key] = val
                if user.get("system") == "Olivya" and int(user.get("Yas","0")) < 18:
                    messagebox.showerror("Xeta", "Olivya ucun yas minimum 18 olmalidir!")
                    return
                messagebox.showinfo("OK", "Melumat deyisdirildi!")
                ed.destroy()
                refresh()

            tk.Button(ed, text="Yadda Saxla", width=20, command=save_edit).pack(pady=8)

        def delete_user():
            sel = listbox.curselection()
            if not sel: return
            idx = sel[0]
            if messagebox.askyesno("Təsdiq", "Secileni silmek isteyirsiniz?"):
                self.data.pop(idx)
                refresh()

        tk.Button(win, text="Deyisdir", width=20, command=edit_user).pack(side="left", padx=5, pady=5)
        tk.Button(win, text="Sil", width=20, command=delete_user).pack(side="left", padx=5, pady=5)
        tk.Button(win, text="Bagla", width=20, command=win.destroy).pack(side="left", padx=5, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
