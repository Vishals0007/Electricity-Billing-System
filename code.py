def calculate_bill(units):
    """Calculate electricity bill based on units consumed."""
    return units * 5  # ₹5 per unit for all units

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
            tk.Label(bill_window, text="Thank you for using our service!", font=("Segoe UI", 11, "italic"), bg="white", fg="#2874A6").pack(pady=(18, 0))
            tk.Button(bill_window, text="Close", command=bill_window.destroy, font=("Segoe UI", 12, "bold"), bg="#2874A6", fg="white", activebackground="#1b4f72", activeforeground="white", bd=0, relief="flat", cursor="hand2").pack(pady=12)
            
            label_result.config(text=f"Total bill: ₹{bill:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter a numeric value for units.")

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
    tk.Label(form_frame, text="Units Consumed:", font=("Segoe UI", 11), bg="white").grid(row=3, column=0, sticky="e", pady=5, padx=5)
    entry_units = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_units.grid(row=3, column=1, pady=5, padx=5)
    tk.Label(form_frame, text="Service Number:", font=("Segoe UI", 11), bg="white").grid(row=4, column=0, sticky="e", pady=5, padx=5)
    entry_service = tk.Entry(form_frame, width=28, font=("Segoe UI", 11), relief="solid", bd=1)
    entry_service.grid(row=4, column=1, pady=5, padx=5)

    # --- Modern Button ---
    button_style = {"font": ("Segoe UI", 12, "bold"), "bg": "#2874A6", "fg": "white", "activebackground": "#1b4f72", "activeforeground": "white", "bd": 0, "relief": "flat", "cursor": "hand2"}
    calc_btn = tk.Button(root, text="Calculate & Print Bill", command=on_calculate, **button_style)
    calc_btn.place(x=390, y=340, width=220, height=44)
    calc_btn.configure(highlightbackground="#2874A6", highlightthickness=2)

    # --- Result Label ---
    label_result = tk.Label(root, text="", font=("Segoe UI", 13, "bold"), fg="#117a65", bg="#f0f4f7")
    label_result.place(x=390, y=400)

    # --- Footer ---
    footer = tk.Label(root, text="© 2025 Electricity Board", font=("Segoe UI", 10, "italic"), bg="#f0f4f7", fg="#888")
    footer.place(x=0, y=470, width=720)

    root.mainloop()

if __name__ == "__main__":
    
    run_gui()
    main()
