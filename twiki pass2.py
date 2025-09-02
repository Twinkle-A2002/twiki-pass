import random
import string
import pandas as pd
import os
import pyperclip
import tkinter as tk
from tkinter import messagebox
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# 🔥 *Google Sheets Authentication*
JSON_PATH = r"C:\\Users\\twink\\OneDrive\\Desktop\\password-generator-454116-2e0d03c62205.json"
SHEET_URL = "https://docs.google.com/spreadsheets/d/1zh89c-7NGuTlB3vdyovQNRIQeZZZKx95PlREf0ZJ6qk/edit?usp=sharing"

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(JSON_PATH, scope)
client = gspread.authorize(creds)
sheet = client.open_by_url(SHEET_URL).sheet1

# 🔥 *Function to Generate a Random Password*
def generate_random_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

# 🔥 *Function to Generate Password Based on Keyword*
def generate_keyword_password(keyword, length=12):
    remaining_length = max(0, length - len(keyword))
    random_part = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=remaining_length))
    return keyword + random_part

# 🔥 *Function to Generate a Specific Password*
def generate_specific_password(specific_word, length=12):
    remaining_length = max(0, length - len(specific_word))
    random_part = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=remaining_length))
    return specific_word + random_part

# 🔥 *Function to Save Passwords to Google Sheets*
def save_to_google_sheets(account, purpose, password):
    try:
        sheet.append_row([account, purpose, password])
        messagebox.showinfo("Success", "Password saved to Google Sheets!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save to Google Sheets: {e}")

# 🔥 *Function to Generate Password and Save*
def generate_password():
    account_name = account_entry.get()
    purpose = purpose_entry.get()
    length = int(length_entry.get()) if length_entry.get().isdigit() else 12
    keyword = keyword_entry.get()
    custom_password = custom_entry.get()
    specific_password = specific_entry.get()
    
    if custom_password:
        password = custom_password
    elif specific_password:
        password = generate_specific_password(specific_password, length)
    elif keyword:
        password = generate_keyword_password(keyword, length)
    else:
        password = generate_random_password(length)
    
    password_var.set(password)
    save_to_google_sheets(account_name, purpose, password)

# 🔥 *Function to Generate and Save a Random Password*
def generate_random_and_save():
    account_name = account_entry.get()
    purpose = purpose_entry.get()
    length = int(length_entry.get()) if length_entry.get().isdigit() else 12
    password = generate_random_password(length)
    password_var.set(password)
    save_to_google_sheets(account_name, purpose, password)

# 🔥 *Function to Copy Password to Clipboard*
def copy_password():
    pyperclip.copy(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# 🎨 *GUI Setup*
root = tk.Tk()
root.title("TWIKI PASS - Password Generator")
root.geometry("600x700")
root.configure(bg="black")

# 🔹 *Labels & Entries with Buttons*
def create_entry_with_button(label_text, entry_var, button_text, command):
    frame = tk.Frame(root, bg="black")
    frame.pack(pady=10)
    
    tk.Label(frame, text=label_text, fg="white", bg="black", font=("Arial", 12, "bold")).pack()
    sub_frame = tk.Frame(frame, bg="black")
    sub_frame.pack()
    
    entry = tk.Entry(sub_frame, width=30, font=("Arial", 12), textvariable=entry_var, justify="center")
    entry.pack(side="left", padx=5)
    
    tk.Button(sub_frame, text=button_text, command=command, fg="black", bg="yellow", font=("Arial", 12, "bold")).pack(side="right", padx=5)
    return entry

# 📝 *Entries*
tk.Label(root, text="TWIKI PASS ⚡", font=("Arial", 20, "bold"), fg="yellow", bg="black").pack(pady=20)
account_var = tk.StringVar()
account_entry = create_entry_with_button("Account Name:", account_var, "👤", lambda: None)

purpose_var = tk.StringVar()
purpose_entry = create_entry_with_button("Password is for:", purpose_var, "📌", lambda: None)

keyword_var = tk.StringVar()
keyword_entry = create_entry_with_button("Keyword (Optional):", keyword_var, "🔑", generate_password)

specific_var = tk.StringVar()
specific_entry = create_entry_with_button("Specific Password (Optional):", specific_var, "🔒", generate_password)

custom_var = tk.StringVar()
custom_entry = create_entry_with_button("Custom Password (Optional):", custom_var, "⚙", lambda: password_var.set(custom_entry.get()))

length_var = tk.StringVar(value="12")
length_entry = create_entry_with_button("Password Length:", length_var, "📏", lambda: None)

# 🔹 *Generate Buttons*
tk.Button(root, text="Generate & Save Random Password 🎲", command=generate_random_and_save, fg="black", bg="yellow", font=("Arial", 12, "bold"), width=30).pack(pady=10)

# 🔹 *Display Password*
password_var = tk.StringVar()
password_display = tk.Entry(root, textvariable=password_var, width=40, font=("Arial", 14, "bold"), state="readonly", justify="center")
password_display.pack(pady=20)

# 🔹 *Copy Button*
tk.Button(root, text="Copy Password 📋", command=copy_password, fg="black", bg="yellow", font=("Arial", 12, "bold"), width=30).pack(pady=10)

# 🔹 *Run GUI*
root.mainloop()