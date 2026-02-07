SAA PDF Unlocker (PIN)
======================

A command-line tool to brute-force numeric PINs on encrypted PDF files.  
Built with Python, PyPDF2, and Colorama for colorful progress output.

> **Disclaimer:**  
> This tool must only be used on files you are authorized to access.  
> It is intended for educational purposes and personal use. Misuse for malicious activities is strictly prohibited.

Features
--------

- Colorful ASCII art banner and footer for a polished CLI experience.
- Brute-force search for numeric PINs of user-specified length.
- Real-time progress display with percentage completion.
- Automatic detection if the PDF is not encrypted.
- Verifies successful decryption by extracting text from the first page.

Requirements
------------

- Python 3.7+
- Dependencies:
  - [PyPDF2](https://pypi.org/project/PyPDF2/)
  - [colorama](https://pypi.org/project/colorama/)

Install dependencies with:

```sh
pip install PyPDF2 colorama
```

Usage
-----

1. Clone or download this repository.
2. Run the script:

     ```sh
     python pdf_unlocker.py
     ```

3. Enter:
     - The full path to the PDF file.
     - The length of the numeric PIN (e.g., 4 for a 4-digit PIN).

**Example:**

```
Enter the full path to the PDF file: /home/user/locked.pdf
Enter the length of the PIN: 4
```

The program will attempt all possible PINs (0000 to 9999) and stop once the correct one is found.

Project Structure
-----------------

```
pdf_unlocker.py   # Main script
README.md         # Documentation
```

Output Example
--------------

```
Searching 4-digit PIN: 0427 -  42.70% done
Found 4-digit PIN: 1234 - 100% done
```

Legal & Ethical Notice
----------------------

- Use this tool only on PDFs you own or are authorized to access.
- Unauthorized use may violate privacy laws and terms of service.
- The author is not responsible for misuse of this program.

Credits
-------

Developed by AmmarSAA  
Libraries: [PyPDF2](https://pypi.org/project/PyPDF2/), [colorama](https://pypi.org/project/colorama/)
