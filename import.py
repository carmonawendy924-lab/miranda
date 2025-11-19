import tkinter as tk 
import random

ideas = ["nayely","sol","sajami","miranda"]
hombres =["leandreo","gustavo","carlos","jonatan"]

def generar():
    ideas = f"{random.choice(ideas)} y {random.choice(hombres)}"
    lbl.config(text=ideas)

root = tk.Tk() 
root.title("menor o mayor")

lbl = tk.Label(root, text="tu  numero es menor", font=("Arial",20))
lbl.pack(pady=10)
a=tk.Entry(root)
a.pack(pady=10)

btn = tk.Button(root,text="ytdjyrtey5e",command=generar)
btn.pack(pady=10)

root.mainloop()

