# file_opration.py
# 📊 Text File Analyzer (Word, Line & Frequency Counter)

## 📌 Description

This project is a Python-based program that analyzes a text file and provides detailed insights such as the number of lines, words, and characters. It also performs **word frequency analysis** to identify the most commonly used words in the file.

The results are displayed in a clear and structured format, making it useful for learning file handling, data processing, and basic data analysis.

---

## 🚀 Features

* 📖 Read data from a text file
* 🔢 Count total:

  * Lines
  * Words
  * Characters (including spaces)
* 🔍 Perform word frequency analysis
* 🔝 Display most common words
* 📊 Structured and readable output
* ⚠️ Error handling for file-related issues

---

## 🛠️ Technologies Used

* Python 3
* File Handling
* Dictionaries (Data Structures)
* String Processing
* Exception Handling

---

## 📂 How It Works

1. User enters the file name
2. Program reads the file content
3. Counts:

   * Number of lines using newline separation
   * Number of words using split()
   * Number of characters using length of text
4. Creates a frequency dictionary for each word
5. Sorts words based on frequency
6. Displays the results in a structured format

---

## ▶️ Usage

### Step 1: Run the program

```bash
python filename.py
```

### Step 2: Provide input

```
Enter file name: data.txt
```

---

## 📄 Example

### Input File (data.txt)

```
hello world
hello python
world is great
```

### Output

```
📊 FILE ANALYSIS RESULT
------------------------------
Total Lines: 3
Total Words: 6
Total Characters: 41

🔝 Most Common Words:
hello : 2
world : 2
python : 1
is : 1
great : 1
```

---

## 🛡️ Error Handling

The program handles the following scenarios:

* ❌ FileNotFoundError → File does not exist
* ❌ PermissionError → Access denied
* ❌ General Exception → Unexpected errors handled gracefully

---

## 💡 Future Improvements

* Ignore common stop words (like "is", "the", "a")
* Display graphical representation using matplotlib
* Save results to a new file
* Add GUI interface using Tkinter
* Support multiple file formats
  
