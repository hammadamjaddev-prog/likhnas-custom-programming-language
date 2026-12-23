# Introduction to Likhnas

Likhnas is a programming language made by Hammad Amjad. It is built using Python and is specifically designed to automate simple tasks related to data analysis and everyday problems.

Here, I, Hammad Amjad, will write down all the plans, ideas, and future features for Likhnas.

The name chosen for the programming language is **Likhnas**. If a company name is specifically needed, it will be called **Likhnas Corporation**. For now, it will be a personal company.

# **DESIGN OF LIKHNAS**

## GUI DESIGN

The Likhnas Command Prompt design is directly influenced by the Windows Command Prompt, although some changes have been made to give it its own style.

The GUI is made using Tkinter, a Python library used to create graphical user interfaces (GUIs).

# CODE DESIGN

## COMMANDS

### likhna

`likhna` is a command used to print specific text or the value of a variable. In the future, it is also expected to support printing Pandas DataFrames, but this feature will be discussed later.

**Usage:**

```
likhna "hello"
# OR
likhna 'hello'
```

**Note:** Likhnas is not quotation-mark sensitive. This means you can use either quotation mark at the beginning and end, even if they are different.

```
likhna 'hello"
# OR
likhna "hello'
```

### banao

`banao` is a command used to create variables. These variables can later be printed using `likho`.

**Note:** If a variable's value is a number but is written inside quotation marks, such as `"1"`, it will still be considered an integer (`1`) instead of text, unlike Python. This will be used in future operations when they are added.

**Usage:**

```
banao <var name> <var value>

banao name "python"
banao int "1"
```

### likho

`likho` is a command similar to `likhna`, but it is designed to print text on new lines. It will also support printing text separated by commas on new lines if the `[]` option is chosen. The `[]` system will be worked on later.

`likho` can also be used to print variables.

**Usage:**

```
likho "hello"

# For variables
likho name
# (if banao name "python" was used)

# Output: python
```
