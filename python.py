from textblob import TextBlob
from tkinter import *

def correct_spelling():
    get_data = enter1.get()
    corr = TextBlob(get_data)
    data = corr.correct()
    enter1.delete(0, END)
    enter2.delete(0, END)
    enter2.insert(0, data)

def main_Window():
    global enter1, enter2
    Win = Tk()
    Win.geometry("500x420")
    Win.resizable(False, False)
    Win.config(bg="#e3f2fd")  # Light blue background
    Win.title("Autocorrect Tool")

    # Top Title
    title_label = Label(Win, text="Autocorrect Tool", font=("Helvetica", 30, "bold"),
                        bg="#0d47a1", fg="white")
    title_label.place(x=0, y=0, width=500, height=60)

    # Incorrect Spelling Label
    label1 = Label(Win, text="Incorrect Spelling", font=("Helvetica", 18, "bold"),
                   bg="#1976d2", fg="white")
    label1.place(x=100, y=80, height=40, width=300)

    # Entry 1
    enter1 = Entry(Win, font=("Helvetica", 16), bg="white")
    enter1.place(x=50, y=130, height=40, width=400)

    # Correct Spelling Label
    label2 = Label(Win, text="Correct Spelling", font=("Helvetica", 18, "bold"),
                   bg="#1976d2", fg="white")
    label2.place(x=100, y=180, height=40, width=300)

    # Entry 2
    enter2 = Entry(Win, font=("Helvetica", 16), bg="white")
    enter2.place(x=50, y=230, height=40, width=400)

    # Button
    button = Button(Win, text="Done", font=("Helvetica", 20, "bold"),
                    bg="#00796b", fg="white", command=correct_spelling)
    button.place(x=200, y=300, height=50, width=100)

    Win.mainloop()

main_Window()
