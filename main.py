# ...existing code...

customers = []  # Global list to store customer details

def calculate_bill(units):
    """Calculate electricity bill based on units consumed."""
    if units <= 100:
        return units * 5  # ₹5 per unit for first 100 units
    elif units <= 200:
        return (100 * 5) + ((units - 100) * 7)  # ₹7 per unit for next 100 units
    else:
        return (100 * 5) + (100 * 7) + ((units - 200) * 10)  # ₹10 per unit above 200

def main():
    print("Welcome to the Electricity Billing System!")
    try:
        units = float(input("Enter the number of units consumed: "))
        if units < 0:
            print("Units cannot be negative.")
            return
        bill = calculate_bill(units)
        print(f"Total bill for {units} units: ₹{bill:.2f}")
    except ValueError:
        print("Invalid input. Please enter a numeric value for units.")

import tkinter as tk
from tkinter import messagebox
import os
import tempfile

def run_gui():
    def on_calculate():
        name = entry_name.get().strip()
        address = entry_address.get().strip()
        service = entry_service.get().strip()
        try:
            units = float(entry_units.get())
            if not name or not address or not service:
                messagebox.showerror("Error", "All fields are required.")
                return
            if units < 0:
                messagebox.showerror("Error", "Units cannot be negative.")
                return
            bill = calculate_bill(units)

            # Store customer details in the global list
            customers.append({
                "name": name,
                "address": address,
                "service": service,
                "units": units,
                "bill": bill
            })

            # --- Modern Bill Window ---
            bill_window = tk.Toplevel(root)
            bill_window.title("Electricity Bill")
            bill_window.geometry("420x400")
            bill_window.configure(bg="white")
            bill_window.resizable(False, False)

            # Bill header with icon and accent
            header_frame = tk.Frame(bill_window, bg="#2874A6")
            header_frame.pack(fill=tk.X)
            tk.Label(header_frame, text="\u26A1", font=("Segoe UI", 28), bg="#2874A6", fg="#f7ca18").pack(side=tk.LEFT, padx=(18, 0), pady=10)
            tk.Label(header_frame, text="ELECTRICITY BILL", font=("Segoe UI", 17, "bold"), bg="#2874A6", fg="white").pack(side=tk.LEFT, padx=18, pady=10)

            # Bill details frame
            details_frame = tk.Frame(bill_window, bg="white")
            details_frame.pack(pady=18, padx=30, fill=tk.BOTH, expand=True)

            def detail_row(label, value, bold=False):
                row = tk.Frame(details_frame, bg="white")
                row.pack(fill=tk.X, pady=4)
                font = ("Segoe UI", 12, "bold") if bold else ("Segoe UI", 12)
                tk.Label(row, text=label, font=font, width=15, anchor="w", bg="white").pack(side=tk.LEFT)
                tk.Label(row, text=value, font=font, anchor="w", bg="white").pack(side=tk.LEFT)

            detail_row("Name:", name)
            detail_row("Address:", address)
            detail_row("Service No:", service)
            detail_row("Units Consumed:", units)
            tk.Frame(details_frame, height=2, bg="#d5dbdb").pack(fill=tk.X, pady=8)
            detail_row("Total Amount:", f"₹{bill:.2f}", bold=True)

            # Thank you message
            tk.Label(
                bill_window,
                text="Thank you for using our service!",
                font=("Segoe UI", 11, "italic"),
                bg="white",
                fg="#2874A6"
            ).pack(pady=(18, 0))

            # Print button
            def print_bill():
                bill_text = (
                    "╔════════════════════════════════════════════╗\n"
                    "║           ELECTRICITY BILL                ║\n"
                    "╠════════════════════════════════════════════╣\n"
                    f"║ Name          : {name:<30}║\n"
                    f"║ Address       : {address:<30}║\n"
                    f"║ Service No    : {service:<30}║\n"
                    f"║ Units Consumed: {units:<30}║\n"
                    "╠════════════════════════════════════════════╣\n"
                    f"║ Total Amount  : ₹{bill:<29.2f}║\n"
                    "╚════════════════════════════════════════════╝\n"
                    "\n"
                    "        Thank you for using our service!\n"
                    "         Powered by Electricity Board\n"
                )
                with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="w", encoding="utf-8") as tmp:
                    tmp.write(bill_text)
                    tmp_path = tmp.name
                os.startfile(tmp_path, "print")

            btn_frame = tk.Frame(bill_window, bg="white")
            btn_frame.pack(pady=12)
            tk.Button(
                btn_frame,
                text="Print",
                command=print_bill,
                font=("Segoe UI", 12, "bold"),
                bg="#117a65",
                fg="white",
                activebackground="#148f77",
                activeforeground="white",
                bd=0,
                relief="flat",
                cursor="hand2",
                width=10
            ).pack(side=tk.LEFT, padx=8)
            tk.Button(
                btn_frame,
                text="Close",
                command=bill_window.destroy,
                font=("Segoe UI", 12, "bold"),
                bg="#2874A6",
                fg="white",
                activebackground="#1b4f72",
                activeforeground="white",
                bd=0,
                relief="flat",
                cursor="hand2",
                width=10
            ).pack(side=tk.LEFT, padx=8)
            
            label_result.config(text=f"Total bill: ₹{bill:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter a numeric value for units.")

    def show_history():
        history_window = tk.Toplevel(root)
        history_window.title("Customer Payment History")
        # Maximize the payment history window
        history_window.state('zoomed')  # This will maximize the window on Windows
        history_window.configure(bg="#f4f8fb")
        history_window.resizable(True, True)

        header = tk.Frame(history_window, bg="#2874A6")
        header.pack(fill=tk.X)
        tk.Label(header, text="\u26A1", font=("Segoe UI", 28, "bold"), bg="#2874A6", fg="#f7ca18").pack(side=tk.LEFT, padx=(18, 0), pady=10)
        tk.Label(header, text="Payment History", font=("Segoe UI", 20, "bold"), bg="#2874A6", fg="white").pack(side=tk.LEFT, padx=18, pady=10)
        tk.Label(header, text="(Paid Customers)", font=("Segoe UI", 12, "italic"), bg="#2874A6", fg="#f7ca18").pack(side=tk.LEFT, padx=10)

        if not customers:
            tk.Label(history_window, text="No payment records found.", font=("Segoe UI", 13, "italic"), bg="#f4f8fb", fg="gray").pack(pady=40)
            return

        table_outer = tk.Frame(history_window, bg="#d6eaf8", bd=3, relief="ridge")
        table_outer.pack(padx=30, pady=25, fill=tk.BOTH, expand=True)

        headers = ["#", "Name", "Service No", "Address", "Units", "Bill (₹)"]
        header_frame = tk.Frame(table_outer, bg="#2874A6")
        header_frame.pack(fill=tk.X)
        for i, h in enumerate(headers):
            tk.Label(
                header_frame, text=h, font=("Segoe UI", 12, "bold"),
                bg="#2874A6", fg="white", width=12 if i == 0 else 14, anchor="w", pady=8
            ).grid(row=0, column=i, padx=2, sticky="nsew")

        table_frame = tk.Frame(table_outer, bg="white")
        table_frame.pack(fill=tk.BOTH, expand=True)

        def on_enter_row(event, row_widgets):
            for w in row_widgets:
                w.configure(bg="#d4efdf")

        def on_leave_row(event, row_widgets, bg_color):
            for w in row_widgets:
                w.configure(bg=bg_color)

        for idx, cust in enumerate(customers):
            bg_color = "#f9f9f9" if idx % 2 == 0 else "#eaf2f8"
            row_widgets = []
            lbl_idx = tk.Label(table_frame, text=str(idx+1), font=("Segoe UI", 11, "bold"), bg=bg_color, anchor="w", width=12)
            lbl_name = tk.Label(table_frame, text=cust["name"], font=("Segoe UI", 11), bg=bg_color, anchor="w", width=14)
            lbl_serv = tk.Label(table_frame, text=cust["service"], font=("Segoe UI", 11), bg=bg_color, anchor="w", width=14)
            lbl_addr = tk.Label(table_frame, text=cust["address"], font=("Segoe UI", 11), bg=bg_color, anchor="w", width=14)
            lbl_units = tk.Label(table_frame, text=cust["units"], font=("Segoe UI", 11), bg=bg_color, anchor="w", width=14)
            lbl_bill = tk.Label(table_frame, text=f"₹{cust['bill']:.2f}", font=("Segoe UI", 11, "bold"), bg=bg_color, anchor="w", width=14, fg="#2874A6")
            row_widgets.extend([lbl_idx, lbl_name, lbl_serv, lbl_addr, lbl_units, lbl_bill])
            for col, widget in enumerate(row_widgets):
                widget.grid(row=idx, column=col, padx=2, sticky="w")
            for w in row_widgets:
                w.bind("<Enter>", lambda e, rw=row_widgets: on_enter_row(e, rw))
                w.bind("<Leave>", lambda e, rw=row_widgets, c=bg_color: on_leave_row(e, rw, c))

        tk.Button(
            history_window, text="Close", command=history_window.destroy,
            font=("Segoe UI", 12, "bold"), bg="#2874A6", fg="white",
            bd=0, relief="flat", cursor="hand2", activebackground="#1b4f72", activeforeground="white"
        ).pack(pady=18)

    root = tk.Tk()
    root.title("Electricity Billing System")
    root.geometry("720x500")
    root.resizable(False, False) 

    title_label = tk.Label(root, text="Electricity Billing System", font=("Arial", 16, "bold"), bg="#2e86c1", fg="white", pady=10)
    title_label.pack(fill=tk.X, pady=(0, 10))

    # --- Modern Banner with Icon and Gradient ---
    from tkinter import Canvas
    banner_frame = tk.Frame(root, bg="#2e86c1", width=200, height=420)
    banner_frame.place(x=0, y=55)
    canvas = Canvas(banner_frame, width=200, height=420, bg="#2e86c1", highlightthickness=0)
    canvas.pack()
    # Lightning icon and gradient effect
    for i in range(0, 420, 2):
        color = f"#2e86c1" if i < 210 else f"#5dade2"
        canvas.create_line(0, i, 200, i, fill=color)
    canvas.create_text(100, 90, text="\u26A1", font=("Arial", 60, "bold"), fill="#f7ca18")
    canvas.create_text(100, 170, text="ELECTRICITY\nBILLING", font=("Arial", 15, "bold"), fill="white", justify="center")
    canvas.create_rectangle(30, 250, 170, 255, fill="#f7ca18", outline="")
    canvas.create_text(100, 300, text="Powering\nYour Life", font=("Arial", 12, "italic"), fill="#d6eaf8", justify="center")

    # --- Modern Card Form Styling ---
    form_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
    form_frame.place(x=250, y=80, width=420, height=220)
    tk.Label(form_frame, text="Customer Details", font=("Segoe UI", 14, "bold"), bg="white", fg="#2874A6").grid(row=0, column=0, columnspan=2, pady=(12, 18))
    tk.Label(form_frame, text="Name:", font=("Segoe UI", 11), bg="white").grid(row=1, column=0, sticky="e", pady=5, padx=5)
    entry_name = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_name.grid(row=1, column=1, pady=5, padx=5)
    tk.Label(form_frame, text="Address:", font=("Segoe UI", 11), bg="white").grid(row=2, column=0, sticky="e", pady=5, padx=5)
    entry_address = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_address.grid(row=2, column=1, pady=5, padx=5)
    # Service Number before Units Consumed in the form
    tk.Label(form_frame, text="Service Number:", font=("Segoe UI", 11), bg="white").grid(row=3, column=0, sticky="e", pady=5, padx=5)
    entry_service = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_service.grid(row=3, column=1, pady=5, padx=5)
    tk.Label(form_frame, text="Units Consumed:", font=("Segoe UI", 11), bg="white").grid(row=4, column=0, sticky="e", pady=5, padx=5)
    entry_units = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_units.grid(row=4, column=1, pady=5, padx=5)

    # --- Modern Button ---
    button_style = {
        "font": ("Segoe UI", 12, "bold"),
        "bg": "#2874A6",
        "fg": "white",
        "activebackground": "#1b4f72",
        "activeforeground": "white",
        "bd": 0,
        "relief": "flat",
        "cursor": "hand2"
    }
    calc_btn = tk.Button(root, text="Calculate Bill", command=on_calculate, **button_style)
    calc_btn.place(x=390, y=340, width=220, height=44)
    calc_btn.configure(highlightbackground="#2874A6", highlightthickness=2)

    # --- View History Button with Icon ---
    history_btn = tk.Button(
        root,
        text="\U0001F4D6  View Payment History",  # Book icon + text
        command=show_history,
        font=("Segoe UI", 12, "bold"),
        bg="#117a65",
        fg="white",
        activebackground="#148f77",
        activeforeground="white",
        bd=0,
        relief="flat",
        cursor="hand2"
    )
    history_btn.place(x=390, y=395, width=220, height=38)

    # --- Result Label ---
    label_result = tk.Label(root, text="", font=("Segoe UI", 13, "bold"), fg="#117a65", bg="#f0f4f7")
    label_result.place(x=390, y=440)

    # --- Footer ---
    footer = tk.Label(root, text="© 2025 Electricity Board", font=("Segoe UI", 10, "italic"), bg="#f0f4f7", fg="#888")
    footer.place(x=0, y=470, width=720)

    root.mainloop()

if __name__ == "__main__":
    run_gui()
    main()