# Introduction to Likhnas

Likhnas is a programming language made by Hammad Amjad. It is built using Python and is designed to help with simple tasks related to data analysis and everyday problems.

The idea behind Likhnas is simple. I wanted to make something of my own, something that I could build, improve, and use for different tasks. Instead of always writing Python code for small things, I wanted to create my own commands that could make those tasks easier.

Likhnas is also a personal project where I can try new ideas, learn more about programming, and turn those ideas into actual features.

Here, I, Hammad Amjad, will write down the plans, ideas, and future features for Likhnas.

The name chosen for the programming language is **Likhnas**. If a company name is needed, it will be called **Likhnas Corporation**. For now, it is a personal company.

# DESIGN OF LIKHNAS

## GUI DESIGN

The Likhnas Command Prompt design is directly influenced by the Windows Command Prompt. I wanted it to have that familiar command prompt look while still having its own style.

The GUI is made using Tkinter, a Python library used to create graphical user interfaces (GUIs).

The reason for having a GUI is to give users a place where they can enter commands and see their results without having to work directly inside a Python terminal.

The GUI currently includes:

- A black background with sky-blue text.
- A command input area where users can enter commands.
- A prompt that displays text.
- A help section that displays information about Likhnas.
- A vertical scrollbar for scrolling up and down.
- A horizontal scrollbar for scrolling left and right.
- Mouse wheel scrolling. Holding Shift while scrolling moves the screen horizontally.
- A directory label that displays the current working directory.
- A resizable window with a minimum size of 600x150.

# CODE DESIGN

## HOW TO USE LIKHNAS

Commands are entered into the command input area.

After writing a command, press Enter to run it.

Some commands need text inside quotation marks, while others use variable names or attributes.

Attributes are written inside square brackets `[]`.

The current working directory is displayed above the command input area. Files can be accessed using their names or their full paths.

## COMMANDS

### help

`help` is a command used to display the help section of Likhnas.

The reason this command exists is to give users a place where they can learn about the language without having to search through the code.

It displays the help text written inside the Python program.

**Usage:**

```python
help
```

**Note:** The help information is written directly inside the `get_help_text()` function, so a separate README.md file is not needed.

### help attributes

`help attributes` is a command used to display all the attributes currently available in Likhnas.

Sometimes users may forget which attributes exist. Instead of having to remember every single one, they can simply use this command to see the available attributes.

It gets the names from `self.available_attributes` and prints each one on a separate line.

**Usage:**

```python
help attributes
```

**Output:**

```text
new_line
clean_file
summary
merge
```

**Note:** This command only displays the attribute names. It does not explain what each attribute does. For that, users can read the ATTRIBUTES section in the help documentation.

### clear

`clear` is a command used to clear the current output from the GUI.

The reason this command exists is simple. As users work with Likhnas, the output area can become filled with text. Sometimes they just want a fresh screen without having to close and reopen the program.

It clears the current output, hides the help section, and resets the output position.

**Usage:**

```python
clear
```

### likhna

`likhna` is a command used to display specific text in the prompt area.

It is one of the basic commands of Likhnas. I wanted a simple way for users to display text without needing to use Python's `print()` function.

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

Variables are important because users should be able to save a value once and use it again whenever they need it.

Instead of writing the same text again and again, users can store it inside a variable.

**Usage:**

```python
banao <var name> <var value>

banao name "python"
banao age "14"
```

**Note:** Currently, variable values are stored as text, even if they contain numbers. Number support for future operations will be worked on later.

Variables are stored while Likhnas is running. They are not saved permanently.

### likho

`likho` is a command used to print text or variable values in the output area.

This is one of the main commands of Likhnas because it allows users to display multiple values together, use variables, and work with attributes.

I wanted this command to do more than just print one piece of text. It should also allow users to combine different values and control how they appear on the screen.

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

You can also mix text and variables.

```python
banao name "Hammad"

likho name "is learning Python"
```

**Output:**

```text
Hammad is learning Python
```

You can use attributes with `likho` to change how the output is displayed or to perform tasks with data files.

More information about these attributes is available in the ATTRIBUTES section.

## ATTRIBUTES

Attributes are written inside square brackets `[]` and are used with commands to change how they work.

The reason attributes exist in Likhnas is to give commands more uses without having to create a completely new command for every small feature.

For example, instead of creating another command just to print text on separate lines, I added `[new_line]` to `likho`.

This also makes it easier to add more features in the future.

Currently, Likhnas has four available attributes.

### new_line

`new_line` is an attribute used with `likho` to print multiple values on separate lines.

I added this because sometimes printing everything on one line is not what the user wants. Having each value on its own line makes the output easier to read.

**Usage:**

```python
likho "hello" "world" [new_line]
```

**Output:**

```text
hello
world
```

You can also use variables with `new_line`.

```python
banao name "Hammad"

likho name "is learning Python" [new_line]
```

**Output:**

```text
Hammad
is learning Python
```

### clean_file

`clean_file` is an attribute used with `likho` to clean a data file.

I wanted Likhnas to have features that are actually useful for data analysis. When working with datasets, the data is not always clean. There can be duplicate rows, missing values, and extra spaces.

Instead of having to write the same cleaning code in Python every time, this attribute allows users to clean their files using one command.

It uses Pandas to read and clean CSV, Excel, and JSON files.

Currently, it does the following:

- Removes duplicate rows.
- Removes rows that are completely empty.
- Changes column names to lowercase.
- Replaces spaces in column names with underscores.
- Removes extra spaces from column names.
- Removes extra spaces from text values.
- Replaces missing text values with `"Unknown"`.
- Replaces missing number values with `0`.
- Saves the cleaned data back into the original file.

**Usage:**

```python
likho "data.csv" [clean_file]
```

**Supported file types:**

```text
.csv
.xlsx
.xls
.json
```

**Output:**

```text
Cleaned: data.csv
```

**Note:** The cleaned data is saved in the same file, so the original data is changed. Make a copy of the file if you want to keep the original data.

### summary

`summary` is an attribute used with `likho` to display basic information about a data file.

When working with a dataset, it is useful to know what is inside it before doing anything else.

For example, users may want to know how many rows and columns a dataset has, whether it contains duplicate rows, or whether some values are missing.

Instead of checking everything separately, this attribute displays that information together.

It uses Pandas to check the file and display:

- Total number of rows.
- Total number of columns.
- Number of duplicate rows.
- Missing values in each column.

If there are no missing values, it displays a message saying that the data is complete.

**Usage:**

```python
likho "data.csv" [summary]
```

**Example Output:**

```text
Rows: 100 | Columns: 5
Duplicate Rows: 2
Missing Values:
  age: 4
  name: 3
```

When there are no missing values:

```text
Rows: 100 | Columns: 5
Duplicate Rows: 0
Missing Values:
None! Data is complete.
```

**Supported file types:**

```text
.csv
.xlsx
.xls
.json
```
### merge

`merge` is an attribute used with `likho` to combine multiple data files into one file.

I added this because working with multiple datasets can sometimes be annoying. For example, imagine having three CSV files containing student records. Instead of combining them manually using Python, users can use this attribute to put their data together.

It uses Pandas to read the files, combine their data, and save everything into an output file.

It supports CSV, Excel, and JSON files.

**Usage:**

```python
likho "file1.csv" "file2.csv" "merged.csv" [merge]
```

Here:

- `file1.csv` is the first file.
- `file2.csv` is the second file.
- `merged.csv` is the output file.

You can also use a folder to select files from it.

**Using a folder:**

```python
likho "data_folder" "file1.csv" "file2.csv" "merged.csv" [merge]
```

**Output:**

```text
Merged 2 files into merged.csv
```

**Note:** The files are combined by stacking their rows together. The output file is created or overwritten with the merged data. You can also merge two or more files at once.

**Supported file types:**

```text
.csv
.xlsx
.xls
.json
```

# FUTURE OF LIKHNAS

Likhnas is still being worked on. There are many things I would like to add, improve, and try in the future.

The main idea is to keep building a language that I can actually use for my own tasks, especially data analysis.

I don't want Likhnas to just be a collection of commands. I want to keep giving it new features and make it easier to use as I learn more about programming.

This documentation will be updated whenever new commands, attributes, or other features are added.

More ideas and features will come as Likhnas grows.