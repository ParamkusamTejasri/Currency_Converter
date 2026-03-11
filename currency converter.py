import tkinter as tk
from tkinter import ttk, messagebox, Button, Label
from PIL import Image, ImageTk
import requests
import matplotlib.pyplot as plt
from datetime import datetime

API_KEY = 'SA0TE8VH7J2FISQ9'


# ---------------- FETCH EXCHANGE RATE ----------------
def get_exchange_rate(from_currency, to_currency):

    try:
        from_currency = from_currency[-4:-1]
        to_currency = to_currency[-4:-1]

        url = f'https://www.alphavantage.co/query?function=CURRENCY_EXCHANGE_RATE&from_currency={from_currency}&to_currency={to_currency}&apikey={API_KEY}'

        r = requests.get(url)
        data = r.json()

        rate = float(data["Realtime Currency Exchange Rate"]["5. Exchange Rate"])
        return rate

    except:
        messagebox.showerror("Error", "Could not fetch exchange rate.")
        return None


# ---------------- FETCH HISTORICAL DATA ----------------
def get_historical_data(from_currency, to_currency):

    try:
        from_currency = from_currency[-4:-1]
        to_currency = to_currency[-4:-1]

        url = f'https://www.alphavantage.co/query?function=FX_DAILY&from_symbol={from_currency}&to_symbol={to_currency}&apikey={API_KEY}'

        r = requests.get(url)
        data = r.json().get("Time Series FX (Daily)", {})

        dates = []
        rates = []

        for date, value in data.items():
            dates.append(datetime.strptime(date, "%Y-%m-%d"))
            rates.append(float(value["4. close"]))

        return dates, rates

    except:
        messagebox.showerror("Error", "Could not retrieve historical data.")
        return [], []


# ---------------- CONVERT FUNCTION ----------------
def convert_currency():

    from_currency = from_currency_combo.get()
    to_currency = to_currency_combo.get()
    amount = amount_entry.get()

    if not amount:
        messagebox.showerror("Error", "Please enter an amount.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Enter valid number.")
        return

    exchange_rate = get_exchange_rate(from_currency, to_currency)

    if exchange_rate:
        converted_amount = amount * exchange_rate

        result_label.config(
            text=f"{amount} {from_currency[-4:-1]} = {converted_amount:.2f} {to_currency[-4:-1]}"
        )


# ---------------- GRAPH FUNCTION ----------------
def show_graph():

    from_currency = from_currency_combo.get()
    to_currency = to_currency_combo.get()

    dates, rates = get_historical_data(from_currency, to_currency)

    if dates and rates:

        plt.figure(figsize=(10, 5))
        plt.plot(dates, rates, marker='o')

        plt.title(f'{from_currency[-4:-1]} to {to_currency[-4:-1]} Exchange Rate')
        plt.xlabel("Date")
        plt.ylabel("Rate")

        plt.show()


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.geometry("1500x946")
root.title("Currency Converter")


# ---------- BACKGROUND IMAGE ----------
img = Image.open("E:/python_projects/currency_converter2.jpeg")
img = img.resize((1500, 946))
bg_image = ImageTk.PhotoImage(img)

background_label = Label(root, image=bg_image)
background_label.place(x=0, y=0)


# ---------- TITLE ----------
Label(
    root,
    text="CURRENCY CONVERTER",
    fg="blue",
    bg="skyblue",
    font=("lucida calligraphy", 45, "bold"),
    width=100
).pack()


# ---------------- SETUP CONVERTER WINDOW ----------------
def setup_converter():

    global from_currency_combo, to_currency_combo, amount_entry, result_label

    converter_window = tk.Toplevel(root)
    converter_window.geometry("1500x946")
    converter_window.title("Currency Converter")

    # Background image for second window
    img2 = Image.open("E:/python_projects/currency_converter1.jpeg")
    img2 = img2.resize((1500, 946))
    bg2 = ImageTk.PhotoImage(img2)

    background_label = Label(converter_window, image=bg2)
    background_label.image = bg2
    background_label.place(x=0, y=0)

    currency_list = [
        "United States Dollar (USD)", "Euro (EUR)", "British Pound (GBP)", "Japanese Yen (JPY)",
        "Australian Dollar (AUD)", "Canadian Dollar (CAD)", "Swiss Franc (CHF)", "Chinese Yuan (CNY)",
        "Indian Rupee (INR)", "Russian Ruble (RUB)", "Brazilian Real (BRL)", "South African Rand (ZAR)"
    ]

    Label(converter_window, text="FROM", font=("Arial", 15), bg="deeppink", fg="white").pack(pady=20)

    from_currency_combo = ttk.Combobox(
        converter_window, values=currency_list, state="readonly", font=("Arial", 14)
    )
    from_currency_combo.set("United States Dollar (USD)")
    from_currency_combo.pack(pady=10)

    Label(converter_window, text="TO", font=("Arial", 15), bg="deeppink", fg="white").pack(pady=20)

    to_currency_combo = ttk.Combobox(
        converter_window, values=currency_list, state="readonly", font=("Arial", 14)
    )
    to_currency_combo.set("Euro (EUR)")
    to_currency_combo.pack(pady=10)

    Label(converter_window, text="AMOUNT", font=("Arial", 15), bg="deeppink", fg="white").pack(pady=20)

    amount_entry = tk.Entry(converter_window, font=("Arial", 14))
    amount_entry.pack(pady=10)

    Button(
        converter_window,
        text="Convert",
        font=("Arial", 15),
        bg="deeppink",
        fg="white",
        command=convert_currency
    ).pack(pady=20)

    Button(
        converter_window,
        text="Show Graph",
        font=("Arial", 15),
        bg="deeppink",
        fg="white",
        command=show_graph
    ).pack(pady=20)

    result_label = Label(converter_window, text="", font=("Arial", 15))
    result_label.pack(pady=20)


# ---------- MAIN BUTTONS ----------
Button(
    root,
    text="LAUNCH",
    font=("lucida calligraphy", 20, "bold"),
    bg="blue",
    fg="white",
    width=10,
    command=setup_converter
).pack(pady=50)

Button(
    root,
    text="QUIT",
    font=("lucida calligraphy", 20, "bold"),
    bg="blue",
    fg="white",
    width=10,
    command=root.quit
).pack(pady=25)


root.mainloop()