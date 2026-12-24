
import tkinter as tk
import os
import re

# Help Text
help_text = """
### likhna

`likhna` is a command used to display specific text in the prompt area.

It supports both single and double quotation marks. The opening and closing quotation marks do not have to be the same.

Usage:

likhna "hello"
# OR
likhna 'hello'


### banao

`banao` is a command used to create variables. These variables can later be printed using `likho`.

Usage:

banao <var name> <var value>

banao name "python"
banao age "14"

Note: Currently, variable values are stored as text, even if they contain numbers.


### likho

`likho` is a command used to print text or variable values in the output area.

It can print multiple values together, and it also supports the `[new_line]` attribute to print each value on a separate line.

Usage:

likho "hello"

For variables:

banao name "python"
likho name

Output:
python

For multiple values:

likho "hello" "world"

Output:
hello world

Using the [new_line] attribute:

likho "hello" "world" [new_line]

Output:
hello
world

You can also use variables with [new_line].

banao name "Hammad"
likho name "is learning Python" [new_line]

Output:
Hammad
is learning Python


### help

`help` is a command used to display this help section.

Usage:

help


### clear

`clear` is a command used to clear the current output from the GUI.

It also hides the help section and resets the output position.

Usage:

clear


## ATTRIBUTES

Attributes are written inside square brackets [] and are used to change how a command works.

### new_line

`new_line` is an attribute used with `likho` to print multiple values on separate lines.

Usage:

likho "first line" "second line" [new_line]
"""


# Make Window
window = tk.Tk()
window.title("Likhna CMD")
window.geometry("1200x600")
window.minsize(600, 150)
window.configure(bg="black")


# --- SCROLLABLE SETUP ---
v_scroll = tk.Scrollbar(window, orient="vertical")
v_scroll.pack(side="right", fill="y")

h_scroll = tk.Scrollbar(window, orient="horizontal")
h_scroll.pack(side="bottom", fill="x")

canvas = tk.Canvas(
    window,
    bg="black",
    highlightthickness=0,
    yscrollcommand=v_scroll.set,
    xscrollcommand=h_scroll.set
)
canvas.pack(side="left", fill="both", expand=True)

v_scroll.config(command=canvas.yview)
h_scroll.config(command=canvas.xview)

container = tk.Frame(canvas, bg="black", width=2000, height=2000)
canvas.create_window((0, 0), window=container, anchor="nw")


def update_scroll_region(event=None):
    container.update_idletasks()

    max_x = 1200
    max_y = 600

    for child in container.winfo_children():
        if child.winfo_manager() == "place":
            max_x = max(
                max_x,
                child.winfo_x() + child.winfo_reqwidth() + 50
            )

            max_y = max(
                max_y,
                child.winfo_y() + child.winfo_reqheight() + 50
            )

    container.config(width=max_x, height=max_y)
    canvas.config(scrollregion=(0, 0, max_x, max_y))


# Mousewheel scrolling
def on_mousewheel(event):
    if event.state & 0x1:
        canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")
    else:
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


canvas.bind_all("<MouseWheel>", on_mousewheel)


# First Label
first_text = tk.Label(
    container,
    text="LIKHNAS [Version 1.0]",
    font=("Consolas", 12),
    fg="skyblue",
    bg="black"
)
first_text.place(x=10, y=10, anchor="nw")


# Second Label
second_text = tk.Label(
    container,
    text="(c) LIKHNAS Corporation. All Rights Reserved",
    font=("Consolas", 12),
    fg="skyblue",
    bg="black"
)
second_text.place(x=10, y=35, anchor="nw")


# Get Python File Directory
current_dir = os.getcwd()

# Directory Prompt
command_label = tk.Label(
    container,
    text=f"<{current_dir[0].capitalize()}{current_dir[1:]}>",
    font=("Consolas", 12),
    fg="skyblue",
    bg="black"
)
command_label.place(x=10, y=65, anchor="nw")


# Class that Handles Commands
class Commands:

    def __init__(self):
        self.variables = {}
        self.available_attributes = ["new_line"]
        self.message_attribute = []
        self.no_of_message_attribute = 1
        self.next_y = 95
        self.output_labels = []

    # Tokenizer: opening and closing quotes can be different
    def tokenize(self, text):

        tokens = []
        i = 0

        while i < len(text):

            if text[i].isspace():
                i += 1
                continue

            # Quoted string
            if text[i] in ('"', "'"):

                i += 1
                start = i

                while i < len(text) and text[i] not in ('"', "'"):
                    i += 1

                if i >= len(text):
                    return None

                tokens.append((text[start:i], True))
                i += 1

            # Attribute
            elif text[i] == "[":

                end = text.find("]", i)

                if end == -1:
                    return None

                tokens.append((text[i:end + 1], False))
                i = end + 1

            # Normal word / variable
            else:

                start = i

                while i < len(text) and not text[i].isspace():
                    i += 1

                tokens.append((text[start:i], False))

        return tokens

    def hide_help(self):
        help_label.place_forget()
        help_label.config(text="")
        prompt_label.place(x=10, y=95, anchor="nw")

    def help(self):
        prompt_label.config(text="")
        prompt_label.place_forget()

        help_label.config(text=help_text)
        help_label.place(x=10, y=95, anchor="nw")

        update_scroll_region()

    def clear_prompt(self):

        for label in self.output_labels:
            label.destroy()

        self.output_labels.clear()
        self.message_attribute.clear()

        prompt_label.config(text="")
        help_label.config(text="")
        help_label.place_forget()

        prompt_label.place(x=10, y=95, anchor="nw")

        self.next_y = 95
        update_scroll_region()

    def print_new_line(self, message):

        new_label = tk.Label(
            container,
            text=str(message),
            font=("Consolas", 12),
            fg="skyblue",
            bg="black",
            anchor="w",
            justify="left"
        )

        new_label.place(x=10, y=self.next_y, anchor="nw")

        self.next_y += 25
        self.output_labels.append(new_label)

        update_scroll_region()

    def likhna(self, message):

        self.hide_help()

        prompt_label.config(text=message)
        command_entry.delete(0, tk.END)

        update_scroll_region()

    def banao(self, var_name, value):

        self.variables[var_name] = value
        command_entry.delete(0, tk.END)

    def likho(self, message):

        self.hide_help()

        prompt_label.config(text=message)
        command_entry.delete(0, tk.END)

        update_scroll_region()

    def run_command(self, event):

        command = command_entry.get().strip()

        # Help
        if command == "help":
            self.clear_prompt()
            self.help()
            command_entry.delete(0, tk.END)
            return

        # Every other command hides help
        self.hide_help()

        # Clear
        if command == "clear":
            self.clear_prompt()
            command_entry.delete(0, tk.END)

        # Likhna
        elif command.startswith("likhna "):

            tokens = self.tokenize(command[7:])

            if tokens is not None and len(tokens) == 1 and tokens[0][1]:
                self.likhna(tokens[0][0])
            else:
                command_entry.delete(0, tk.END)

        # Likho
        elif command.startswith("likho "):

            self.message_attribute = []
            tokens = self.tokenize(command[6:])

            if tokens is None:
                command_entry.delete(0, tk.END)
                return

            new_line_requested = False

            for value, quoted in tokens:

                if not quoted and value.startswith("[") and value.endswith("]"):

                    if value[1:-1] in self.available_attributes:

                        if value[1:-1] == "new_line":
                            new_line_requested = True

                elif not quoted and value in self.variables:

                    self.message_attribute.append(
                        str(self.variables[value])
                    )

                else:
                    self.message_attribute.append(value)

            # Multiple values + new_line
            if new_line_requested and len(self.message_attribute) > 1:

                for message in self.message_attribute:
                    self.print_new_line(message)

            # Single value or normal output
            elif self.message_attribute:

                self.print_new_line(
                    " ".join(self.message_attribute)
                )

            self.message_attribute.clear()
            command_entry.delete(0, tk.END)

        # Banao
        elif command.startswith("banao "):

            tokens = self.tokenize(command[6:])

            if (
                tokens is not None
                and len(tokens) == 2
                and not tokens[0][1]
                and tokens[1][1]
            ):

                var_name = tokens[0][0]
                value = tokens[1][0]

                if var_name:
                    self.banao(var_name, value)

            else:
                command_entry.delete(0, tk.END)


handler = Commands()


# Input
command_entry = tk.Entry(
    container,
    font=("Consolas", 12),
    fg="skyblue",
    bg="black",
    insertbackground="white",
    insertwidth=3,
    bd=0,
    relief="flat",
    highlightthickness=0,
    width=100
)

window.update_idletasks()

entry_x = (
    command_label.winfo_x()
    + command_label.winfo_reqwidth()
    + 2
)

command_entry.place(
    x=entry_x,
    y=68,
    anchor="nw"
)

command_entry.focus_set()
command_entry.bind("<Return>", handler.run_command)


# Prompt
prompt_label = tk.Label(
    container,
    font=("Consolas", 12),
    fg="skyblue",
    bg="black"
)
prompt_label.place(x=10, y=95, anchor="nw")


# Help (hidden until called)
help_label = tk.Label(
    container,
    font=("Consolas", 12),
    fg="skyblue",
    bg="black",
    wraplength=580,
    justify="left"
)


update_scroll_region()


# Keep Running
window.mainloop()
