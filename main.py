import tkinter as tk

ui = tk.Tk()

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
START_X = 10
START_Y = 10

ui.title("Testing")
ui.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{START_X}+{START_Y}")

label = tk.Label(ui)
label.config(text="Testing label", font=("Comic Sans MS", 24, "bold"))
label.pack()


text_input = tk.Entry(ui)
text_input.insert(0, "Name")


def get_letter(event):
    if label["text"] == "Testing label":
        label["text"] = ""
    if event.char != "\t" and event.char != "\n":
        label["text"] += event.char


def delete_letter(_):
    label["text"] = label["text"][: len(label["text"]) - 1]


text_input.bind("<Key>", get_letter)
text_input.bind("<BackSpace>", delete_letter)
text_input.pack()


def btn_event():
    label["text"] = f"Name: {text_input.get()}"


btn = tk.Button(ui)
btn.config(text="Click", command=btn_event)
btn.pack()

big_text_input = tk.Text(ui)
big_text_input.config(width=50, height=5)
big_text_input.insert(tk.END, "Description")

# print(big_text_input.get("1.0", tk.END))

big_text_input.pack()


def get_spin_box_value():
    print(spin_box.get())


spin_box = tk.Spinbox(ui)
spin_box.config(from_=0, to=10, width=10, command=get_spin_box_value)

spin_box.pack()


def get_scale(value):
    print(value)


scale = tk.Scale(ui)
scale.config(from_=0, to=100, width=25, length=150, command=get_scale)
scale.pack()


def get_check_state():
    print(check_state.get())


check_state = tk.IntVar()
check_btn = tk.Checkbutton(ui)
check_btn.config(text="On / Off", variable=check_state, command=get_check_state)
check_state.get()
check_btn.pack()

radio_btn1 = tk.Radiobutton(ui)
radio_btn2 = tk.Radiobutton(ui)


def get_radio_state():
    print(radio_state.get())


radio_state = tk.IntVar()
radio_btn1.config(
    text="option1", value=2, variable=radio_state, command=get_radio_state
)
radio_btn2.config(
    text="option2", value=2, variable=radio_state, command=get_radio_state
)

radio_btn1.pack()
radio_btn2.pack()


list_box_frame = tk.Frame(ui)
list_box = tk.Listbox(list_box_frame)

scroll_bar = tk.Scrollbar(list_box_frame)
scroll_bar.config(orient=tk.VERTICAL, command=list_box.yview)
list_box.config(yscrollcommand=scroll_bar.set, selectmode=tk.EXTENDED)

options = [
    "One",
    "Two",
    "Three",
    "Four",
    "Five",
    "Six",
    "Seven",
    "Eight",
    "Nine",
    "Ten",
    "Eleven",
    "Twelve",
    "Thirteen",
]
for option in options:
    list_box.insert(tk.END, option)


def get_list_box(_):
    for selection in list_box.curselection():
        print(list_box.get(selection))


list_box.bind("<<ListboxSelect>>", get_list_box)

list_box_frame.pack()
scroll_bar.pack(side=tk.RIGHT, fill=tk.Y)
list_box.pack()


ui.mainloop()
