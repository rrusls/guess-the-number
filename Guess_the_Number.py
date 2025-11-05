from tkinter import *
from tkinter import messagebox
from random import randrange
import os

if __name__ == "__main__":
    if not os.path.exists("record.txt"):
        with open("record.txt", 'w') as file:
            file.write("99999999999")

    root = Tk()
    root.title("Guess the Number Mini Game")
    root.geometry('345x200')
    root.resizable(False,False)

    # Greetings
    greetings = Label(root, text='Hello! Welcome to my mini-game Guess the Number.\n Thank you for playing my game!',justify="center",anchor="center")
    greetings.grid()

    # Number
    guessed_number = randrange(1, 1001)
    thinking_of_number = Label(root, text="")
    thinking_of_number.configure(text="I'm thinking of some number. Can you guess it? (1-1000)")
    thinking_of_number.grid(column=0, row=1)

    # Answer
    answer = Label(root, text="")
    answer.grid(column=0, row=7)

    # Attempts
    attempts = Label(root, text="Attempts: ")
    attempts.grid()
    atts = 0

    # Record
    with open('record.txt', 'r') as f:
        content = f.read().strip()

    record = 0
    curr_record = 0
    curr_record_str = Label(root, text="Current record: " + str(content))
    curr_record_str.grid()
    record_beated = Label(root, text="")

    def number_validation_check(n):
        if not n:
            return "empty"
        if n[0] == '-':
            return "negative"
        if '.' in n or ',' in n or '/' in n:
            return "float"
        elif not n.isdigit():
            return "invalid"
        n1 = int(n)
        if n1 < 1:
            return "too_small"
        if n1 > 1000:
            return "exceeded"
        else:
            return "good"

    # Guess The Number
    txt = Entry(root, width=5)
    txt.grid(column=0, row=2)

    # Entire Logic
    def clicked():
        n = txt.get()
        number_from_user = "Your Guess: " + n
        global atts
        attempts.configure(text="Attempts: " + str(atts))
        greetings.configure(text=number_from_user)
        status = number_validation_check(n)

        # Borderline Values
        if status == "empty":
            answer.configure(text="You didn't enter anything. Please enter number 1-1000.")
        elif status == "invalid":
            answer.configure(text="This doesn't seem like a number.")
            return
        elif status == "too_small":
            answer.configure(text="This number is too small. Please enter a digit 1-1000.")
            return
        elif status == "exceeded":
            answer.configure(text="This number has exceeded the limit. Please enter a digit 1-1000.")
            return
        elif status == "negative":
            answer.configure(text="Hey! Don't use negative numbers. Try using a number 1-1000.")
            return
        elif status == "float":
            answer.configure(text="Rational number?! Don't use them here. Try again, buddy.")
            return
        else:
            if int(n) > guessed_number:
                answer.configure(text="Woah! That's too big.")
                atts += 1
                attempts.configure(text="Attempts: " + str(atts))
                attempts.grid()
                return
            if int(n) < guessed_number:
                answer.configure(text="My number is bigger than that.")
                atts += 1
                attempts.configure(text="Attempts: " + str(atts))
                attempts.grid()
                return
            if int(n) == guessed_number:
                answer.configure(text="Alright, you guessed it!")
                record = atts
                # Reading the old record
                with open("record.txt", 'r') as file:
                    content = file.read()

                if record < int(content):
                    record_beated.configure(text="New high score! " + str(record))
                    record_beated.grid()
                    curr_record_str.configure(text="Current record: " + str(record))
                    curr_record_str.grid()
                    with open("record.txt", 'w') as file:
                        file.write(str(record))

            def check():
                yes_or_no = messagebox.askyesno("Guess the Number", message="Want to play again?")
                if yes_or_no == True:
                    answer.configure(text="")
                    record_beated.configure(text="")
                    attempts.configure(text="Attempts: ")
                    txt.delete(0, END)
                    greetings.configure(text="Your Guess: ")
                    global atts
                    atts = 0
                    global guessed_number
                    guessed_number = randrange(1, 1001)
                    thinking_of_number.configure(text="I'm thinking of some number. Can you guess it? (1-1000)")
                    return
                elif yes_or_no == False:
                    root.destroy()

            check()

    btn = Button(root, text="Guess number", fg="black", command=clicked)
    btn.grid(column=0, row=6)

    root.mainloop()
