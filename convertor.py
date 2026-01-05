import tkinter as tk
from tkinter import ttk, messagebox
import requests

# 💡 Your Access Key
ACCESS_KEY = "0ykcwnc4BDys3yduHPwPFRPU2pjdPy3H"

# List of valid currencies (from your provided CURRENCIES list)
CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF",
    "CNY", "INR", "SGD", "RUB", "BRL"
]

# Function to convert currency
def convert():
    try:
        amount = float(amount_entry.get())
        from_curr = from_currency.get()
        to_curr = to_currency.get()

        if from_curr not in CURRENCIES or to_curr not in CURRENCIES:
            messagebox.showerror("Input Error", "Please select valid currencies.")
            return

        # API request URL with the base and target currencies
        url = f"https://api.apilayer.com/exchangerates_data/convert?from={from_curr}&to={to_curr}&amount={amount}"

        # Sending the request to the API
        headers = {
            "apikey": ACCESS_KEY
        }

        response = requests.get(url, headers=headers)

        # Checking if the response is successful
        if response.status_code == 200:
            data = response.json()

            if data.get("result") is not None:
                result = round(data["result"], 2)
                result_var.set(f"{amount} {from_curr} = {result} {to_curr}")
            else:
                messagebox.showerror("Conversion Error", "Error: Could not retrieve the result from API.")
        else:
            messagebox.showerror("API Error", f"Failed to fetch data. Status Code: {response.status_code}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Setup Tkinter window
app = tk.Tk()
app.title("Currency Converter")
app.geometry("400x320")
app.configure(bg="white")

# Heading
tk.Label(app, text="Currency Converter", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

# Amount Entry
tk.Label(app, text="Enter Amount:", font=("Arial", 12), bg="white").pack()
amount_entry = tk.Entry(app, font=("Arial", 12), justify='center')
amount_entry.pack(pady=5)

# Currency Dropdowns
frame = tk.Frame(app, bg="white")
frame.pack(pady=10)

from_currency = ttk.Combobox(frame, values=CURRENCIES, font=("Arial", 12), width=10, state="readonly")
from_currency.set("USD")
from_currency.pack(side="left", padx=10)

to_currency = ttk.Combobox(frame, values=CURRENCIES, font=("Arial", 12), width=10, state="readonly")
to_currency.set("INR")
to_currency.pack(side="right", padx=10)

# Convert Button
tk.Button(app, text="Convert", font=("Arial", 12), bg="#28a745", fg="white", command=convert).pack(pady=15)

# Result Display
result_var = tk.StringVar()
tk.Label(app, textvariable=result_var, font=("Arial", 14, "bold"), fg="#333", bg="white").pack(pady=10)

# Run App
app.mainloop()
