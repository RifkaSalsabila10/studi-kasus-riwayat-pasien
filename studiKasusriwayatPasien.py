import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import ttkbootstrap as tb
from datetime import datetime

import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

# ================= FIREBASE =================

cred=credentials.Certificate("projecthawari-bd1e7-firebase-adminsdk-fbsvc-03bfb48e9e.json")

firebase_admin.initialize_app(cred,{
'databaseURL': 'https://projecthawari-bd1e7-default-rtdb.firebaseio.com/'
})

ref=db.reference("riwayat_medis")


# ================= STACK =================

class MedicalStack:

    def __init__(self):
        self.stack=[]

    def push(self,data):
        self.stack.append(data)

    def pop(self):

        if self.is_empty():
            return None

        return self.stack.pop()

    def peek(self):

        if self.is_empty():
            return None

        return self.stack[-1]

    def is_empty(self):
        return len(self.stack)==0

stack=MedicalStack()

# ================= FUNCTION =================

def tambah_data():

    nama = entryNama.get()
    umur = entryUmur.get()
    diagnosa = entryDiagnosa.get()

    if nama == "" or umur == "" or diagnosa == "":

        messagebox.showwarning(
            "Peringatan",
            "Isi semua data"
        )

        return

    waktu = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    data = {

        "nama": nama,
        "umur": umur,
        "diagnosa": diagnosa,
        "waktu": waktu

    }

    firebase_ref = ref.push(data)

    data["firebase_key"] = firebase_ref.key

    stack.push(data)

    tampil_data()

    clear_input()

    messagebox.showinfo(
        "Berhasil",
        "Data pasien ditambahkan"
    )

def undo_data():

    data = stack.pop()

    if data is None:

        messagebox.showwarning(
            "Info",
            "Tidak ada data"
        )

        return

   
    ref.child(data["firebase_key"]).delete()

    tampil_data()

    messagebox.showinfo(
        "Undo",
        f"Data {data['nama']} dibatalkan"
    )

def lihat_terakhir():

    data=stack.peek()

    if data is None:

        messagebox.showwarning(
            "Info",
            "Data kosong"
        )

        return

    isi=f"""
Nama : {data['nama']}
Umur : {data['umur']}
Diagnosa : {data['diagnosa']}
Waktu : {data['waktu']}
"""

    messagebox.showinfo(
        "Data Terakhir",
        isi
    )

def tampil_data():

    table.delete(*table.get_children())

    for item in reversed(stack.stack):

        table.insert(
            '',
            tk.END,
            values=(

                item["nama"],
                item["umur"],
                item["diagnosa"],
                item["waktu"]

            )
        )

def clear_input():

    entryNama.delete(0,tk.END)
    entryUmur.delete(0,tk.END)
    entryDiagnosa.delete(0,tk.END)

# ================= GUI =================


app=tb.Window(
    themename="flatly"
)
app.title(
    "sistem riwayat pasien"
)
app.geometry("900x550")
judul=tb.Label(

    app,
    text="Medical History Stack System",
    font=("Arial",20,"bold")

)

judul.pack(
    pady=15
)

frame=tb.Frame(app)
frame.pack()


tb.Label(
    frame,
    text="Nama Pasien"
).grid(
    row=0,
    column=0,
    padx=10,
    pady=10
)

entryNama=tb.Entry(
    frame,
    width=30
)

entryNama.grid(
    row=0,
    column=1
)



tb.Label(
    frame,
    text="Umur"
).grid(
    row=1,
    column=0
)

entryUmur=tb.Entry(
    frame,
    width=30
)

entryUmur.grid(
    row=1,
    column=1
)

tb.Label(
    frame,
    text="Diagnosa"
).grid(
    row=2,
    column=0
)

entryDiagnosa=tb.Entry(
    frame,
    width=30
)

entryDiagnosa.grid(
    row=2,
    column=1
)




btnFrame=tb.Frame(app)
btnFrame.pack(
    pady=15
)


tb.Button(

    btnFrame,
    text="Tambah Data",
    bootstyle="success",
    command=tambah_data

).grid(
    row=0,
    column=0,
    padx=10
)

tb.Button(

    btnFrame,
    text="Undo",
    bootstyle="danger",
    command=undo_data

).grid(
    row=0,
    column=1,
    padx=10
)

tb.Button(

    btnFrame,
    text="Lihat Terakhir",
    bootstyle="primary",
    command=lihat_terakhir

).grid(
    row=0,
    column=2,
    padx=10
)

table=ttk.Treeview(

    app,
    columns=(

        "Nama",
        "Umur",
        "Diagnosa",
        "Waktu"

    ),

    show="headings",
    height=12

)

table.heading(
    "Nama",
    text="Nama"
)

table.heading(
    "Umur",
    text="Umur"
)

table.heading(
    "Diagnosa",
    text="Diagnosa"
)

table.heading(
    "Waktu",
    text="Waktu"
)

table.column(
    "Nama",
    width=150
)

table.column(
    "Umur",
    width=80
)

table.column(
    "Diagnosa",
    width=250
)

table.column(
    "Waktu",
    width=250
)

table.pack(
    padx=20,
    pady=20
)

app.mainloop()