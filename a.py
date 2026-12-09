from tkinter import *
from tkinter import messagebox

# ------------------Main Window------------------
root = Tk()
root.title("Domination Counter")
root.configure(bg='light blue')
root.geometry("650x400")

label1 = Label(root, text="Hey user! Welcome to the Domination Counter Application.", font=("Arial", 24), bg='light blue')
label1.place(relx=0.5, y=0.1, anchor=CENTER)

# -------------------- Message Function --------------------
def msg():
   MsgBox = messagebox.showinfo("Alert","Do you want to calculate the domination Count?")
   if MsgBox == 'ok':
      topwin()

# Button 
button1 = Button(root, text="Let's get started!", command=msg, bg='brown', fg='white')
button1.place(x=260, y=360)

#-------------------- Top Window --------------------
def topwin():
   top = Toplevel(root)
   top.title("Currency Domination Counter")
   top.configure(bg='light grey')
   top.geometry('600x400')

   # Labels & Entries
   label = Label(top, text="Enter total amount", font=("Arial", 14), bg='light grey')
   entry = Entry(top)
   lbl = Label(top,text="Here are number of notes for each denomination",bg='light grey')

   l1 = Label(top, text="2000", bg='light grey')
   l2 = Label(top, text="500", bg='light grey')
   l3 = Label(top, text="100", bg='light grey')

   t1 = Entry(top)
   t2 = Entry(top)
   t3 = Entry(top)

# ------------------ Calculator Function -----------------
   def calculator():
      try:
         amount = int(entry.get())
         #3700 :3700//2000=1, 1700//500 = 3, 200//100=2
         notes_2000 = amount // 2000
         amount %= 2000

         notes_500 = amount // 500
         amount %= 500

         notes_100 = amount // 100

         t1.delete(0, END)
         t2.delete(0, END)
         t3.delete(0, END)

         t1.insert(0, str(notes_2000))
         t2.insert(0, str(notes_500))
         t3.insert(0, str(notes_100))

      except ValueError:
         messagebox.showerror("Error", "Please enter a valid number.")

   # Button
   button = Button(top, text="Calculate", command=calculator, bg='brown', fg='white')

   # Placement
   label.place(x=230, y=50)
   entry.place(x=200, y=80)
   button.place(x=240, y=120)
   lbl.place(x=140, y=170)

   l1.place(x=180, y=200)
   l2.place(x=180, y=230)
   l3.place(x=180, y=260)

   t1.place(x=270, y=200)
   t2.place(x=270, y=230)
   t3.place(x=270, y=260)

# Run App
root.mainloop()