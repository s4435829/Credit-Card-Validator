# 💳 Credit Card Validity Checker

An interactive program and useful tool built to help you check the validity of any credit card number, using the mathematical logic of **Luhn's Algorithm** in an organised programming sequence to represent the flow technically.

Furthermore, this tool can even specify the card issuers (e.g., Visa, MasterCard, JCB, etc.) and display the results in an eye-catching, elegant table.



## ✨ Features

- **Mathematical Validation:** Implements Luhn's algorithm to ensure the card number is checksum-valid.
- **IIN Detection:** Automatically identifies major card providers:
  - **Visa** (16 digits)
  - **MasterCard** (16 digits)
  - **American Express** (15 digits)
  - **JCB, Discover, and Diner's Club**.
- **Elegant CLI:** Uses the `Rich` library to provide a clean, colorful, and professional terminal interface.
- **Robust Input Handling:** Built-in error handling for non-numeric inputs and invalid entries.

## 🛠️ Built With

- **Language:** Python 3.x
- **UI Library:** [Rich](https://github.com/Textualize/rich) (for professional terminal formatting)

## 📐 How It Works

The program validates the card number through a series of logical steps:
1. **Reverse** the digit sequence.
2. **Double** the value of every second digit.
3. **Subtract 9** from results greater than 9.
4. **Sum** all digits and verify if the total is divisible by 10.



## 🚀 Getting Started

### Prerequisites
Make sure you have the `rich` library installed:
```bash
pip install rich
```

### Installation & Usage
1. Clone this repository or download the main.py file.
2. Run the program:
    ```bash
    python main.py
    ```
    
## 👤 Author
### Muayad Adel Al-Imam
Software Engineering & AI Enthusiast
Inspired by the precision of Arabic Calligraphy and the logic of Computer Science.