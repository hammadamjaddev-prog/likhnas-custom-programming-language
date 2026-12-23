import tkinter as tk
import os

# Make Window
window = tk.Tk()
window.title("Likhna CMD")
window.geometry("600x400")
window.minsize(600, 150)
window.configure(bg="black")

# First Command Prompt Label text
first_text = tk.Label(window, text="Hammad LIKHNAS [Version 1.0]", font=["Consolas", 12], fg="skyblue", bg='black')
first_text.place(x=10, y=10, anchor="nw")

# Second Command Prompt Label text
second_text = tk.Label(window, text="(c) LIKHNAS Corporation. All Rights Reserved", font=["Consolas", 12], fg="skyblue", bg='black')
second_text.place(x=10, y=35, anchor="nw")

# Get Python File Directory using OS Module
current_dir = os.getcwd()

# Label of Current Directory of Python File
command_label = tk.Label(window, text=f"<{current_dir[0].capitalize()}{current_dir[1:]}> ", font=["Consolas", 12], fg="skyblue", bg='black')
command_label.place(x=10, y=65, anchor="nw")

# Class that Handles Prompt of command
class Commands:
    def __init__(self):
        self.variables = {}

    def likhna(self, message):
        prompt_label.config(text=message)
        command_entry.delete(0, tk.END)

    def banao(self, var_name, value):
        self.variables[var_name] = value
        command_entry.delete(0, tk.END)
    
    def likho(self, message):
        prompt_label.config(text=message)
        command_entry.delete(0, tk.END)

    def run_command(self, event):
        command = command_entry.get()

        # Likhna
        if command.startswith("likhna "):
            if (command[7] == '"' or command[7] == "'") and (command[-1] == '"' or command[-1] == "'"):
                message = command[8:-1].strip()
                self.likhna(message)

        # Likho
        elif command.startswith("likho "):
            if (command[6] == '"' or command[6] == "'") and (command[-1] == '"' or command[-1] == "'"):
                message = command[7:-1].strip()
                self.likho(message)
            # Will Be worked On Later
            # elif command[6:].split(" ", 1)[1].startswith("["):
            #     print_value = command[6:].split(" ", 1)[0]
            #     brackets = command[6:].split(" ", 1)[1]

            # Printing Variable using Likho
            else:
                message = command[6:].strip()
                self.likho(self.variables[message])
        # Banao
        elif command.startswith("banao "):
            if command[6:].find(" ") != -1:
                var_name = command[6:].split(" ", 1)[0]
                value = command[6:].split(" ", 1)[1].strip()

                if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
                    value = value[1:-1]

                self.banao(var_name, value)

handler = Commands()
# Input given by user that will determine the prompt
command_entry = tk.Entry(window, font=["Consolas", 12], fg="skyblue", bg="black", insertbackground="white", insertwidth=3, bd=0, highlightthickness=0)

command_entry.place(x=command_label.winfo_reqwidth() + 0, y=67, anchor="nw")
command_entry.focus_set()
command_entry.bind("<Return>", handler.run_command)

# Prompt Configuration like color and font.
prompt_label = tk.Label(window, font=["Consolas", 12], fg="skyblue", bg='black')
prompt_label.place(x=10, y=95, anchor="nw")

# Keep running until Closed
window.mainloop()