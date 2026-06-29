from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0          # Tracks how many work/break sessions have happened
timer = None      # Holds the reference to the running countdown so we can cancel it


# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    """Stops the running countdown and resets the UI back to its starting state."""
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    label_timer.config(text="Timer")
    check_marks.config(text="")
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    """Decides whether the next session is Work, Short Break, or Long Break,
    then kicks off the countdown for that session."""
    global reps
    reps += 1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    # Every 8th rep (4 work sessions completed) -> long break
    if reps % 8 == 0:
        count_down(long_break_sec)
        label_timer.config(text="Long-Break", fg=RED, bg=YELLOW)
    # Every even rep -> short break
    elif reps % 2 == 0:
        count_down(short_break_sec)
        label_timer.config(text="Short-Break", fg=PINK, bg=YELLOW)
    # Every odd rep -> work session
    else:
        count_down(work_sec)
        label_timer.config(text="Work")


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    """Updates the on-screen timer every second. When it reaches 0,
    automatically starts the next session and updates the checkmarks."""
    count_min = math.floor(count / 60)
    count_sec = count % 60

    # Add a leading zero to seconds under 10 (e.g. "05" instead of "5")
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    if count > 0:
        # Still counting down - call this same function again in 1 second
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        # Countdown finished - calculate checkmarks BEFORE starting the
        # next session, otherwise reps changes too early and the count is wrong
        mark = ""
        for _ in range(math.floor(reps / 2)):
            mark += "✅"
        check_marks.config(text=mark)

        # Now move on to the next work/break session
        start_timer()


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

label_timer = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 40))
label_timer.grid(column=1, row=0)

button_start = Button(text="Start", command=start_timer)
button_start.grid(column=0, row=2)

button_reset = Button(text="Reset", command=reset_timer)
button_reset.grid(column=2, row=2)

check_marks = Label(fg=GREEN, bg=YELLOW)
check_marks.grid(column=1, row=3)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="White", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

window.mainloop()