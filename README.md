# 🔐 Password Generator Using Python

## 📖 Description

This is a simple Password Generator built using Python. The program allows users to generate a secure and random password by choosing the number of letters, numbers, and special characters they want to include.

The password is generated using Python's `random` module and then shuffled to ensure maximum randomness and security.

---

## ✨ Features

- Generate custom passwords
- Supports uppercase and lowercase letters
- Includes numbers (0-9)
- Includes special characters
- Randomly shuffles the generated password
- Easy to understand and beginner-friendly code

---

## 🛠️ Technologies Used

- Python 3
- Random Module

---

## 🚀 How It Works

1. User enters the number of letters.
2. User enters the number of numbers.
3. User enters the number of special characters.
4. The program randomly selects characters from predefined lists.
5. All characters are combined into a password.
6. The password is shuffled for better randomness.
7. The final password is displayed.

---

## 💻 Main Code Logic

### Select Random Letters

```python
password += random.choice(letter)
```

### Select Random Numbers

```python
password += random.choice(number)
```

### Select Random Special Characters

```python
password += random.choice(character)
```

### Shuffle Generated Password

```python
shuffled_password = ''.join(
    random.sample(password, len(password))
)
```

This line rearranges all characters in a random order, making the password more secure and unpredictable.

---

## 📌 Example Output

```text
Welcome To Password Generator

How many letters do you want?
5

How many numbers do you want?
3

How many characters do you want?
2

Generated Password:
aP7#k2Z@9f
```

---

## 📚 Python Concepts Used

- Variables
- Lists
- For Loops
- User Input
- Random Module
- String Concatenation
- Random Sampling
- Password Generation

---

## 🎯 Learning Objectives

This project was created to practice:

- Python Fundamentals
- Working with Lists
- Looping Techniques
- String Manipulation
- Random Data Generation
- Problem Solving Skills

---

## 🔮 Future Improvements

- Password Strength Checker
- Copy Password to Clipboard
- GUI Version using Tkinter
- Save Password to File
- Multiple Password Generation
- Custom Character Selection

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

---

## ⭐ Support

If you found this project helpful, please give this repository a **Star ⭐** and share it with others.

Happy Coding! 🚀
