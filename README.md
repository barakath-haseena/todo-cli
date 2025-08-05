# 📝 Console-Based To-Do List App

This is a simple **console-based To-Do List application** built in Python as part of my internship tasks. It allows users to **add**, **remove**, and **view** their daily tasks. Tasks are **stored persistently** using a text file so that data is retained across sessions.

---

## 🔧 Features

- Add new tasks  
- Remove completed tasks  
- View all current tasks  
- Tasks are saved in a text file for persistence  

---

## 💾 How It Works

- All tasks are stored in a list during runtime.
- The list is saved to a `tasks.txt` file using Python’s built-in `open()` function.
- When the app starts, it reads from `tasks.txt` to load any previously saved tasks.
- Simple command-line interface guides the user through available actions.

---

## 🚀 How to Run

1. Clone this repository or download the files.
2. Make sure Python is installed.
3. Run the app using the command below:

```bash
python todo.py