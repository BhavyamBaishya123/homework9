
from tkinter import *

root = Tk()
root.title("Reading Schedule Planner")
root.geometry("300x200")

def planner():
    win = Toplevel(root)
    win.title("Reading Planner")

    Label(win, text="Total Pages").pack()
    pages = Entry(win)
    pages.pack()

    Label(win, text="Pages Per Day").pack()
    daily = Entry(win)
    daily.pack()

    result = Label(win, text="")
    result.pack()

    def calculate():
        try:
            p = int(pages.get())
            d = int(daily.get())

            days = p // d
            left = p % d

            result.config(text="Days: " + str(days) +
                          "\nRemaining Pages: " + str(left))
        except:
            result.config(text="Enter valid numbers!")

    Button(win, text="Calculate", command=calculate).pack()

Label(root, text="Reading Schedule Planner").pack(pady=20)
Button(root, text="Open Planner", command=planner).pack()

root.mainloop()
