
import tkinter as tk
from tkinter import filedialog
import json
import os
import shutil
import uuid

selected_files = []
os.makedirs("orders", exist_ok=True)


def select_documents():
    files = filedialog.askopenfilenames(
        title="Select Appraisal Documents",
        filetypes=[
            ("PDF Documents", "*.pdf"),
            ("Word Documents", "*.docx")
        ]
    )

    for file in files:
        if file not in selected_files:
            selected_files.append(file)
            document_list.insert(tk.END, os.path.basename(file))


def remove_document():
    selection = document_list.curselection()

    if selection:
        index = selection[0]
        selected_files.pop(index)
        document_list.delete(index)


def create_order():
    order = {
        "order_name": order_name.get().strip(),
        "property_address": address.get().strip(),
        "client": client.get().strip(),
        "due_date": due_date.get().strip()
    }

    if not all(order.values()):
        status.config(text="Fill in all fields.", fg="red")
        return

    order_id = str(uuid.uuid4())[:8]
    order["order_id"] = order_id

    order_folder = os.path.join("orders", order_id)
    document_folder = os.path.join(order_folder, "documents")

    os.makedirs(document_folder)

    order["documents"] = []

    for file in selected_files:
        filename = os.path.basename(file)
        destination = os.path.join(document_folder, filename)

        while os.path.exists(destination):
            filename = "copy_" + filename
            destination = os.path.join(document_folder, filename)

        shutil.copy(file, destination)
        order["documents"].append(filename)

    with open(os.path.join(order_folder, "order.json"), "w") as file:
        json.dump(order, file, indent=4)

    status.config(text="Order created successfully!", fg="green")

    order_name.delete(0, tk.END)
    address.delete(0, tk.END)
    client.delete(0, tk.END)
    due_date.delete(0, tk.END)

    selected_files.clear()
    document_list.delete(0, tk.END)


#GUI setup
window = tk.Tk()
window.title("Agentic Appraisals")
window.geometry("500x600")

tk.Label(window, text="Create New Order",
         font=("Arial", 20)).pack(pady=15)

tk.Label(window, text="Order Name").pack()
order_name = tk.Entry(window, width=45)
order_name.pack(pady=5)

tk.Label(window, text="Property Address").pack()
address = tk.Entry(window, width=45)
address.pack(pady=5)

tk.Label(window, text="Client").pack()
client = tk.Entry(window, width=45)
client.pack(pady=5)

tk.Label(window, text="Due Date").pack()
due_date = tk.Entry(window, width=45)
due_date.pack(pady=5)

tk.Label(window, text="Order Documents",
         font=("Arial", 14)).pack(pady=10)

tk.Button(window, text="Select Documents",
          command=select_documents).pack()

document_list = tk.Listbox(window, width=45, height=6)
document_list.pack(pady=10)

tk.Button(window, text="Remove Selected Document",
          command=remove_document).pack()

tk.Button(window, text="Create Order",
          command=create_order).pack(pady=20)

status = tk.Label(window, text="")
status.pack()

window.mainloop()

