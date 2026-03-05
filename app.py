import tkinter as tk
from tkinter import messagebox
def calculate():
    try:
        price = float(price_entry.get())
        discount = float(discount_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Price and Discount must be numbers!")
        reset()
        return
    if price <= 0:
        messagebox.showerror("Invalid Price", "Price must be above 0!")
        reset()
        return
    if discount > 100 or discount < 0:
        messagebox.showerror("Invalid Discount", "Discount must be 0-100!")
        reset()
        return
    discount_amount = price * discount / 100
    final_price = price - discount_amount

    result_label.config(text=f"Final Price: Rp. {final_price:.2f}")

def reset():
    price_entry.delete(0, tk.END)
    discount_entry.delete(0, tk.END)
    result_label.config(text="")

window = tk.Tk()
window.geometry("420x420")
window.title("Discount Calculator")

tk.Label(window, text="Original Price").pack(pady=(5,0))
price_entry = tk.Entry(window)
price_entry.pack()

tk.Label(window, text="Discount (%)").pack(pady=(5,0))
discount_entry = tk.Entry(window)
discount_entry.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=(10,0))

result_label = tk.Label(window, text="")
result_label.pack(pady=5)

window.mainloop()
