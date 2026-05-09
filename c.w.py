from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("Advanced Denomination Counter")
root.geometry("700x450")
root.configure(bg="#e6f2ff")
title = Label(root, text="Denominator Counter", font=("Arial", 20, "bold"), bg= "#e6f2ff")
title.pack(pady=10)
frame1 = Frame(root, bg="#cce0ff", padx=20, pady=20)
frame1.pack(pady=10)
Label(frame1, text="Enter Amount:", font=("Arial", 12), bg="#cce0ff").grid(row=0, column=0, padx=10, pady=5)
entry_aount = Entry(frame1, font=("Arial", 12))
entry_amount.grid(row=0, column=1, padx=10)
entry_amount.bind("<Return>", lambda event:calculate())

frame2 = Frame(root, bg="#d9f2d9", padx=20, pady=20)
frame2.pack(pady=10)
denominations = [2000, 500, 200, 100, 50, 20, 10]
result_entries = {}
row_num = 0
for note in denominations:
    Label(frame2, text=f"{note} Tk:", font=("Arial", 11), bg="#d9f2d9").grid(row=row_num, column=0, padx=10, pady=3)
    e = Entry(frame2, width=10)
    e.grid(row=row_num, column=1)
    result_entries[note] = e 
    row_num += 1
total_label = Label(root, text="Total Notes:0", font=("Arial", 12, "bold", bg="#e6f2ff"))
total_label.pack(pady=10)
def calculate():
    try:
        amount = int(entry_amount.get())
        total_notes = 0
        for e in result_entries.values():
            e.delete(0, END)
        for note in denominations:
            count = amount // note
            amount %= note
            result_entries[note].insert(END, str(count))
            total_notes += count

        total_label.config(text=f"Total Notes: {total_notes}")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number!")

def reset():
    entry_amount.delete(0, END)
    for e in result_entries.values():
        e.delete(0, END)
    total_label.config("text="Total Notes: 0")
                       
btn_frame = Frame(root, bg="#e6f2ff")
btn_frame.pack(pady=10)
Button(btn_frame, text="Calculate", command=calculate, bg="green", fg="whit", width=12).grid(row=0,column=0, padx=10)
Button(btn_frame, text="Reset", command=reset, bg="red", fg="white", width=12).grid(row=0, column=1, pady=10)
root.mainloop()