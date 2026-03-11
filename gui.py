import os
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk

from core_system import (
    analyze_order_1,
    analyze_order_2,
    analyze_order_3,
    system_to_result_dict,
)
from plots import show_bode_plot, show_nyquist_plot, show_root_locus
from routh_utils import routh_hurwitz_table, routh_table_to_string


class ControlSystemApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Aplikasi Analisis Sistem Kendali")
        self.root.geometry("980x680")

        self.current_system = None
        self.order_var = tk.StringVar(value="1")
        self.entries = {}
        self.profile_photo = None

        self._build_ui()
        self._render_inputs()

    def _build_ui(self):
        main = ttk.Frame(self.root, padding=12)
        main.pack(fill="both", expand=True)

        title = ttk.Label(
            main,
            text="Analisis Sistem Orde 1, 2, dan 3",
            font=("Arial", 16, "bold")
        )
        title.pack(anchor="w", pady=(0, 12))

        top = ttk.Frame(main)
        top.pack(fill="x", pady=(0, 10))

        ttk.Label(top, text="Pilih orde sistem:").pack(side="left")

        order_combo = ttk.Combobox(
            top,
            textvariable=self.order_var,
            values=["1", "2", "3"],
            width=8,
            state="readonly",
        )
        order_combo.pack(side="left", padx=8)
        order_combo.bind("<<ComboboxSelected>>", lambda e: self._render_inputs())

        self.notebook = ttk.Notebook(main)
        self.notebook.pack(fill="both", expand=True)

        self.tab_input = ttk.Frame(self.notebook, padding=12)
        self.tab_result = ttk.Frame(self.notebook, padding=12)
        self.tab_routh = ttk.Frame(self.notebook, padding=12)
        self.tab_profile = ttk.Frame(self.notebook, padding=12)

        self.notebook.add(self.tab_input, text="Input Sistem")
        self.notebook.add(self.tab_result, text="Hasil Dasar")
        self.notebook.add(self.tab_routh, text="Routh-Hurwitz")
        self.notebook.add(self.tab_profile, text="Profil Developer")

        self.input_frame = ttk.LabelFrame(
            self.tab_input,
            text="Masukkan koefisien persamaan"
        )
        self.input_frame.pack(fill="x", pady=(0, 12))

        button_frame = ttk.Frame(self.tab_input)
        button_frame.pack(fill="x")

        ttk.Button(
            button_frame,
            text="Hitung Sistem",
            command=self.calculate_system
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            button_frame,
            text="Reset",
            command=self.reset_inputs
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            button_frame,
            text="Bode Plot",
            command=self.open_bode
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            button_frame,
            text="Nyquist Plot",
            command=self.open_nyquist
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            button_frame,
            text="Root Locus",
            command=self.open_root_locus
        ).pack(side="left", padx=(0, 8))

        info = ttk.Label(
            self.tab_input,
            text=(
                "Catatan: Root locus pada program ini diasumsikan untuk unity feedback "
                "dengan fungsi alih G(s) = b0 / penyebut(s)."
            ),
            foreground="gray",
            wraplength=850,
        )
        info.pack(anchor="w", pady=(14, 0))

        self.result_text = tk.Text(
            self.tab_result,
            height=28,
            wrap="word",
            font=("Consolas", 11)
        )
        self.result_text.pack(fill="both", expand=True)

        self.routh_text = tk.Text(
            self.tab_routh,
            height=28,
            wrap="none",
            font=("Consolas", 11)
        )
        self.routh_text.pack(fill="both", expand=True)

        self.profile_section()

    def profile_section(self):
        profile_title = ttk.Label(
            self.tab_profile,
            text="Profil Developer",
            font=("Arial", 14, "bold")
        )
        profile_title.pack(pady=10)

        base_dir = os.path.dirname(os.path.abspath(__file__))
        photo_path = os.path.join(
            base_dir,
            "pictures",
            "Screenshot 2026-03-12 010037.png"
        )

        if os.path.exists(photo_path):
            img = Image.open(photo_path)
            img = img.resize((220, 220))
            self.profile_photo = ImageTk.PhotoImage(img)

            photo_label = ttk.Label(self.tab_profile, image=self.profile_photo)
            photo_label.pack(pady=10)
        else:
            ttk.Label(
                self.tab_profile,
                text="Foto profil tidak ditemukan.",
                foreground="red"
            ).pack(pady=10)

        profile_info = (
            "Nama : Muhamad Zhalfa Aulia Gammaila\n"
            "NIM : 241354018\n"
            "Angkatan : 2024\n"
            "Prodi : D4 - Teknik Elektronik\n"
            "Politeknik Negeri Bandung\n"
            "Nomor Telepon : +62 897-6333-922\n"
            "Email : zhalfaaulia6@gmail.com\n"
            "Instagram : @jhaplaauplia\n"
            "Kata Kata Mutiara : see things as they are, not how you want them to be"
        )

        profile_label = ttk.Label(
            self.tab_profile,
            text=profile_info,
            font=("Arial", 12),
            justify="left"
        )
        profile_label.pack(pady=10, anchor="w")

    def _render_inputs(self):
        for widget in self.input_frame.winfo_children():
            widget.destroy()

        self.entries.clear()
        order = int(self.order_var.get())

        if order == 1:
            coeffs = ["a1", "a0", "b0"]
            equation = "a1*y'(t) + a0*y(t) = b0*x(t)"
        elif order == 2:
            coeffs = ["a2", "a1", "a0", "b0"]
            equation = "a2*y''(t) + a1*y'(t) + a0*y(t) = b0*x(t)"
        else:
            coeffs = ["a3", "a2", "a1", "a0", "b0"]
            equation = "a3*y'''(t) + a2*y''(t) + a1*y'(t) + a0*y(t) = b0*x(t)"

        ttk.Label(
            self.input_frame,
            text=f"Bentuk persamaan: {equation}",
            font=("Arial", 11, "bold")
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 14))

        for i, name in enumerate(coeffs, start=1):
            ttk.Label(self.input_frame, text=f"{name}:").grid(
                row=i, column=0, sticky="w", padx=10, pady=6
            )
            entry = ttk.Entry(self.input_frame, width=24)
            entry.grid(row=i, column=1, sticky="w", padx=10, pady=6)
            self.entries[name] = entry

    def _parse_inputs(self):
        values = {}
        for name, entry in self.entries.items():
            raw = entry.get().strip()
            if not raw:
                raise ValueError(f"Input {name} masih kosong.")
            try:
                values[name] = float(raw)
            except ValueError as exc:
                raise ValueError(f"Input {name} harus berupa angka.") from exc
        return values

    def calculate_system(self):
        try:
            values = self._parse_inputs()
            order = int(self.order_var.get())

            if order == 1:
                self.current_system = analyze_order_1(
                    values["a1"], values["a0"], values["b0"]
                )
            elif order == 2:
                self.current_system = analyze_order_2(
                    values["a2"], values["a1"], values["a0"], values["b0"]
                )
            else:
                self.current_system = analyze_order_3(
                    values["a3"], values["a2"], values["a1"], values["a0"], values["b0"]
                )

            self._show_results()
            self._show_routh()
            self.notebook.select(self.tab_result)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _show_results(self):
        self.result_text.delete("1.0", tk.END)
        result = system_to_result_dict(self.current_system)

        for key, value in result.items():
            if isinstance(value, list):
                self.result_text.insert(tk.END, f"{key}:\n")
                for item in value:
                    self.result_text.insert(tk.END, f"  - {item}\n")
            else:
                self.result_text.insert(tk.END, f"{key}: {value}\n")

    def _show_routh(self):
        self.routh_text.delete("1.0", tk.END)

        coeffs = self.current_system.denominator
        table, sign_changes, stability = routh_hurwitz_table(coeffs)

        text = []
        text.append("TABEL ROUTH-HURWITZ\n")
        text.append(routh_table_to_string(coeffs, table))
        text.append("\n\nInterpretasi:")
        text.append(f"Perubahan tanda pada kolom pertama = {sign_changes}")
        text.append(f"Kesimpulan stabilitas = {stability}")

        self.routh_text.insert(tk.END, "\n".join(text))

    def reset_inputs(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.result_text.delete("1.0", tk.END)
        self.routh_text.delete("1.0", tk.END)
        self.current_system = None

    def _ensure_system_ready(self):
        if self.current_system is None:
            raise ValueError("Silakan hitung sistem terlebih dahulu.")

    def open_bode(self):
        try:
            self._ensure_system_ready()
            show_bode_plot(
                self.current_system.numerator,
                self.current_system.denominator
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def open_nyquist(self):
        try:
            self._ensure_system_ready()
            show_nyquist_plot(
                self.current_system.numerator,
                self.current_system.denominator
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def open_root_locus(self):
        try:
            self._ensure_system_ready()
            show_root_locus(
                self.current_system.numerator,
                self.current_system.denominator
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
