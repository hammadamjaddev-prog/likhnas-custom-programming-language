# Introduction to Likhnas

Likhnas is a programming language made by Hammad Amjad. It is built using Python and is designed to help with simple tasks related to data analysis and everyday problems.

Here, I, Hammad Amjad, will write down the plans, ideas, and future features for Likhnas.

The name chosen for the programming language is **Likhnas**. If a company name is needed, it will be called **Likhnas Corporation**. For now, it is a personal company.

# DESIGN OF LIKHNAS

## GUI DESIGN

The Likhnas Command Prompt design is directly influenced by the Windows Command Prompt, although some changes have been made to give it its own style.

The GUI is made using Tkinter, a Python library used to create graphical user interfaces (GUIs).

The GUI currently includes:

- A black background with sky-blue text.
- A command input area where users can enter commands.
- A prompt that displays text.
- A help section that displays information from the README.md file.
- A vertical scrollbar for scrolling up and down.
- A horizontal scrollbar for scrolling left and right.
- Mouse wheel scrolling. Holding Shift while scrolling moves the screen horizontally.

# CODE DESIGN

## COMMANDS

### help

`help` is a command used to display the help section of Likhnas.

It reads the `README.md` file and displays everything starting from the `### likhna` heading.

**Usage:**

```python
help
```

### clear

`clear` is a command used to clear the current output from the GUI.

It also hides the help section and resets the output position.

**Usage:**

```python
clear
```

### likhna

`likhna` is a command used to display specific text in the prompt area.

It supports both single and double quotation marks. The opening and closing quotation marks do not have to be the same.

**Usage:**

```python
likhna "hello"
# OR
likhna 'hello'
```

**Note:** Likhnas is not quotation-mark sensitive.

```python
likhna 'hello"
# OR
likhna "hello'
```

### banao

`banao` is a command used to create variables. These variables can later be printed using `likho`.

**Usage:**

```python
banao <var name> <var value>

banao name "python"
banao age "14"
```

**Note:** Currently, variable values are stored as text, even if they contain numbers. Number support for future operations will be worked on later.

### likho

`likho` is a command used to print text or variable values in the output area.

It can print multiple values together, and it also supports the `[new_line]` attribute to print each value on a separate line.

**Usage:**

```python
likho "hello"
```

**For variables:**

```python
banao name "python"

likho name
```

**Output:**

```text
python
```

**For multiple values:**

```python
likho "hello" "world"
```

**Output:**

```text
hello world
```

**Using the `[new_line]` attribute:**

```python
likho "hello" "world" [new_line]
```

**Output:**

```text
hello
world
```

You can also use variables with `[new_line]`.

```python
banao name "Hammad"

likho name "is learning Python" [new_line]
```

**Output:**

```text
Hammad
is learning Python
```

## ATTRIBUTES

Attributes are written inside square brackets `[]` and are used to change how a command works.

### new_line

`new_line` is an attribute used with `likho` to print multiple values on separate lines.

**Usage:**

```python
likho "first line" "second line" [new_line]
```

More attributes may be added in the future.