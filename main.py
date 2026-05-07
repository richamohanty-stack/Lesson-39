import tkinter as tk

def multiply():
    num1 = int(entry1.get())
    num2 = int(entry2.get())

    product = num1 * num2

    result.config(text="\nProduct = " + str(product))

root = tk.Tk()
root.title("Product Calculator")

entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="×").pack()

entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Multiply", command=multiply).pack()

result = tk.Label(root, text="")
result.pack()

root.mainloop()