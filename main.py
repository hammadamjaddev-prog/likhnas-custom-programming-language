import os
import re
import tkinter as tk
import pandas as pd
import numpy as np

# ==========================================
# 1. CONSTANTS & HELP TEXT
# ==========================================
BG_COLOR = "black"
TEXT_COLOR = "skyblue"
FONT_STYLE = ("Consolas", 12)

# ==========================================
# 2. WINDOW & SCROLLABLE CANVAS SETUP
# ==========================================
window = tk.Tk()
window.title("Likhna CMD")
window.geometry("1200x600")
window.minsize(600, 150)
window.configure(bg=BG_COLOR)

v_scroll = tk.Scrollbar(window, orient="vertical")
v_scroll.pack(side="right", fill="y")

h_scroll = tk.Scrollbar(window, orient="horizontal")
h_scroll.pack(side="bottom", fill="x")

canvas = tk.Canvas(
    window,
    bg=BG_COLOR,
    highlightthickness=0,
    yscrollcommand=v_scroll.set,
    xscrollcommand=h_scroll.set,
)
canvas.pack(side="left", fill="both", expand=True)

v_scroll.config(command=canvas.yview)
h_scroll.config(command=canvas.xview)

container = tk.Frame(canvas, bg=BG_COLOR, width=2000, height=2000)
canvas.create_window((0, 0), window=container, anchor="nw")


def update_scroll_region(event=None):
    container.update_idletasks()
    max_x = 1200
    max_y = 600

    for child in container.winfo_children():
        if child.winfo_manager() == "place":
            max_x = max(max_x, child.winfo_x() + child.winfo_reqwidth() + 50)
            max_y = max(max_y, child.winfo_y() + child.winfo_reqheight() + 50)

    container.config(width=max_x, height=max_y)
    canvas.config(scrollregion=(0, 0, max_x, max_y))


def on_mousewheel(event):
    if event.state & 0x1:
        canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")
    else:
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


canvas.bind_all("<MouseWheel>", on_mousewheel)

# ==========================================
# 3. STATIC HEADER & DIRECTORY LABELS
# ==========================================
first_text = tk.Label(container, text="LIKHNAS [Version 1.0]", font=FONT_STYLE, fg=TEXT_COLOR, bg=BG_COLOR)
first_text.place(x=10, y=10, anchor="nw")

second_text = tk.Label(container, text="(c) LIKHNAS Corporation. All Rights Reserved", font=FONT_STYLE, fg=TEXT_COLOR, bg=BG_COLOR)
second_text.place(x=10, y=35, anchor="nw")

current_dir = os.getcwd()
dir_text = f"<{current_dir[0].capitalize()}{current_dir[1:]}>"
command_label = tk.Label(container, text=dir_text, font=FONT_STYLE, fg=TEXT_COLOR, bg=BG_COLOR)
command_label.place(x=10, y=65, anchor="nw")

# ==========================================
# 4. COMMAND HANDLER & TOKENIZER
# ==========================================
class Commands:
    def __init__(self):
        self.variables = {}
        self.available_attributes = ["new_line", "clean_file", "summary", "merge"]
        self.message_attribute = []
        self.no_of_message_attribute = 1
        self.next_y = 95
        self.output_labels = []

    def tokenize(self, text):
        """Splits input into (value, is_quoted) tokens. Opening/closing quotes can differ."""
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

            # Attribute [like_this]
            elif text[i] == "[":
                end = text.find("]", i)
                if end == -1:
                    return None
                tokens.append((text[i : end + 1], False))
                i = end + 1

            # Normal word / variable
            else:
                start = i
                while i < len(text) and not text[i].isspace():
                    i += 1
                tokens.append((text[start:i], False))

        return tokens

    # --- UI Helpers ---
    def hide_help(self):
        help_label.place_forget()
        help_label.config(text="")
        prompt_label.place(x=10, y=95, anchor="nw")

    def help(self):
        prompt_label.config(text="")
        prompt_label.place_forget()
        help_label.config(text=get_help_text())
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
            font=FONT_STYLE,
            fg=TEXT_COLOR,
            bg=BG_COLOR,
            anchor="w",
            justify="left",
        )
        new_label.place(x=10, y=self.next_y, anchor="nw")
        self.next_y += 25
        self.output_labels.append(new_label)
        update_scroll_region()

    def print_attributes(self):
        for attribute in self.available_attributes:
            self.print_new_line(attribute)
    
    # --- Individual Commands ---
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

    # --- Main Command Router ---
    def run_command(self, event):
        command = command_entry.get().strip()

        if command == "help":
            self.clear_prompt()
            self.help()
            command_entry.delete(0, tk.END)
            return

        # Every other command hides help
        self.hide_help()

        if command == "clear":
            self.clear_prompt()
            command_entry.delete(0, tk.END)
        
        elif command.startswith("help attributes"):
            self.clear_prompt()
            self.print_attributes()
            command_entry.delete(0, tk.END)

        elif command.startswith("likhna "):
            tokens = self.tokenize(command[7:])
            if tokens is not None and len(tokens) == 1 and tokens[0][1]:
                self.likhna(tokens[0][0])
            else:
                command_entry.delete(0, tk.END)

        elif command.startswith("likho "):
            self.message_attribute = []
            tokens = self.tokenize(command[6:])
            if tokens is None:
                command_entry.delete(0, tk.END)
                return

            new_line_requested = False
            clean_file_requested = False
            summary_requested = False
            merge_requested = False

            for value, quoted in tokens:
                if not quoted and value.startswith("[") and value.endswith("]"):
                    if value[1:-1] in self.available_attributes and value[1:-1] == "new_line":
                        new_line_requested = True
                    elif value[1:-1] in self.available_attributes and value[1:-1] == "clean_file":
                        clean_file_requested = True
                    elif value[1:-1] in self.available_attributes and value[1:-1] == "summary":
                        summary_requested = True   
                    elif value[1:-1] in self.available_attributes and value[1:-1] == "merge":
                        merge_requested = True
                elif not quoted and value in self.variables:
                    self.message_attribute.append(str(self.variables[value]))
                else:
                    self.message_attribute.append(value)

            if new_line_requested and len(self.message_attribute) > 1:
                for message in self.message_attribute:
                    self.print_new_line(message)
            elif clean_file_requested and len(self.message_attribute) == 1:
                file_name = self.message_attribute[0]

                # 1. Read based on file extension
                if file_name.endswith(".csv"):
                    df = pd.read_csv(file_name)
                elif file_name.endswith((".xlsx", ".xls")):
                    df = pd.read_excel(file_name)
                elif file_name.endswith(".json"):
                    df = pd.read_json(file_name)
                else:
                    self.print_new_line("Unsupported file type! Use .csv, .xlsx, or .json")
                    self.message_attribute.clear()
                    command_entry.delete(0, tk.END)
                    return

                # 2. Clean the DataFrame
                df = df.drop_duplicates()
                df = df.dropna(how="all")
                df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

                # Strip spaces & fill missing text with "Unknown"
                for col in df.select_dtypes(include=["object", "string"]).columns:
                    df[col] = df[col].str.strip().fillna("Unknown")

                # Fill missing numbers with 0
                for col in df.select_dtypes(include="number").columns:
                    df[col] = df[col].fillna(0)

                # 3. Save back to the file!
                if file_name.endswith(".csv"):
                    df.to_csv(file_name, index=False)
                elif file_name.endswith((".xlsx", ".xls")):
                    df.to_excel(file_name, index=False)
                elif file_name.endswith(".json"):
                    df.to_json(file_name, orient="records", indent=4)

                self.print_new_line(f"Cleaned: {file_name}")

            elif summary_requested and len(self.message_attribute) == 1:
                file_name = self.message_attribute[0]
                # 1. Read based on file extension
                if file_name.endswith(".csv"):
                    df = pd.read_csv(file_name)
                elif file_name.endswith((".xlsx", ".xls")):
                    df = pd.read_excel(file_name)
                elif file_name.endswith(".json"):
                    df = pd.read_json(file_name)
                else:
                    self.print_new_line("Unsupported file type! Use .csv, .xlsx, or .json")
                    self.message_attribute.clear()
                    command_entry.delete(0, tk.END)
                    return
                rows, cols = df.shape
                duplicates = df.duplicated().sum()
                missing = df.isna().sum()
                missing_cols = missing[missing > 0]  # Only show columns that actually have missing values

                self.print_new_line(f"Rows: {rows} | Columns: {cols}")
                self.print_new_line(f"Duplicate Rows: {duplicates}")
                self.print_new_line("Missing Values:")

                # <-- Replace the old single print_new_line(missing_cols...) line with this:
                if missing_cols.empty:
                    self.print_new_line("None! Data is complete.")
                else:
                    for col_name, count in missing_cols.items():
                        self.print_new_line(f"  {col_name}: {count}")

            elif merge_requested and len(self.message_attribute) >= 3:
                first_item = self.message_attribute[0]
                output_file = self.message_attribute[-1]

                # Case 1: First item is a folder -> look inside that folder for the given files
                if os.path.isdir(first_item):
                    folder_path = first_item
                    file_names = self.message_attribute[1:-1]

                    if not file_names:
                        self.print_new_line("Please specify which files inside the folder to merge.")
                        self.message_attribute.clear()
                        command_entry.delete(0, tk.END)
                        return

                    input_files = [os.path.join(folder_path, name) for name in file_names]

                # Case 2: First item is NOT a folder -> treat all items except last as direct files
                else:
                    input_files = self.message_attribute[:-1]

                all_tables = []

                # Read each file (supports .csv, .xlsx, .xls, .json)
                for file_path in input_files:
                    if os.path.isdir(file_path):
                        self.print_new_line(f"Expected a file, but found a folder: {file_path}")
                        self.message_attribute.clear()
                        command_entry.delete(0, tk.END)
                        return

                    if not os.path.exists(file_path):
                        self.print_new_line(f"File not found: {file_path}")
                        self.message_attribute.clear()
                        command_entry.delete(0, tk.END)
                        return

                    if file_path.endswith(".csv"):
                        df = pd.read_csv(file_path)
                    elif file_path.endswith((".xlsx", ".xls")):
                        df = pd.read_excel(file_path)
                    elif file_path.endswith(".json"):
                        df = pd.read_json(file_path)
                    else:
                        self.print_new_line(f"Unsupported file type: {file_path}")
                        self.message_attribute.clear()
                        command_entry.delete(0, tk.END)
                        return

                    all_tables.append(df)

                # Merge all tables and save to output_file
                merged_df = pd.concat(all_tables, ignore_index=True)

                if output_file.endswith(".csv"):
                    merged_df.to_csv(output_file, index=False)
                elif output_file.endswith((".xlsx", ".xls")):
                    merged_df.to_excel(output_file, index=False)
                elif output_file.endswith(".json"):
                    merged_df.to_json(output_file, orient="records", indent=4)
                else:
                    self.print_new_line("Unsupported output file type! Use .csv, .xlsx, or .json")
                    self.message_attribute.clear()
                    command_entry.delete(0, tk.END)
                    return

                self.print_new_line(f"Merged {len(input_files)} files into {output_file}")


                # 2. Stack all tables together and save to the last filename
                merged_df = pd.concat(all_tables, ignore_index=True)

                if output_file.endswith(".csv"):
                    merged_df.to_csv(output_file, index=False)
                elif output_file.endswith((".xlsx", ".xls")):
                    merged_df.to_excel(output_file, index=False)
                elif output_file.endswith(".json"):
                    merged_df.to_json(output_file, orient="records", indent=4)

                self.print_new_line(f"Merged {len(input_files)} files into {output_file}")


            elif self.message_attribute:
                self.print_new_line(" ".join(self.message_attribute))

            self.message_attribute.clear()
            command_entry.delete(0, tk.END)

        elif command.startswith("banao "):
            tokens = self.tokenize(command[6:])
            if tokens is not None and len(tokens) == 2 and not tokens[0][1] and tokens[1][1]:
                var_name = tokens[0][0]
                value = tokens[1][0]
                if var_name:
                    self.banao(var_name, value)
            else:
                command_entry.delete(0, tk.END)


# ==========================================
# 5. INPUT, OUTPUT & HELP WIDGETS
# ==========================================
handler = Commands()

command_entry = tk.Entry(
    container,
    font=FONT_STYLE,
    fg=TEXT_COLOR,
    bg=BG_COLOR,
    insertbackground="white",
    insertwidth=3,
    bd=0,
    relief="flat",
    highlightthickness=0,
    width=100,
)

window.update_idletasks()
entry_x = command_label.winfo_x() + command_label.winfo_reqwidth() + 2
command_entry.place(x=entry_x, y=68, anchor="nw")
command_entry.focus_set()
command_entry.bind("<Return>", handler.run_command)

prompt_label = tk.Label(container, font=FONT_STYLE, fg=TEXT_COLOR, bg=BG_COLOR)
prompt_label.place(x=10, y=95, anchor="nw")

help_label = tk.Label(
    container,
    font=FONT_STYLE,
    fg=TEXT_COLOR,
    bg=BG_COLOR,
    wraplength=580,
    justify="left",
)

def get_help_text():
    return """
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

update_scroll_region()
window.mainloop()