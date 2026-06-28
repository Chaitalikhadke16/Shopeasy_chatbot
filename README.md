# ShopEasy Customer Service Chatbot

### BCA 2nd Year Internship Project | Rule-Based NLP in Python

---

## What This Project Does

A chatbot that answers common customer service questions using keyword matching.
No machine learning. No internet. No extra libraries. Just Python.

---

## Files in This Project

```
shopeasy_chatbot/
  chatbot.py        <-- THE MAIN FILE (run this)
  test_chatbot.py   <-- Tests to verify everything works
  requirements.txt  <-- Lists dependencies (none needed!)
  README.md         <-- This file
```

---

## How to Run (3 Steps Only)

### Step 1 - Check Python is installed

```
python --version
```

Should show Python 3.x. If not, download from python.org

### Step 2 - Go to the project folder

```
cd shopeasy_chatbot
```

### Step 3 - Run the chatbot

```
python chatbot.py
```

That's it! The bot will start immediately.

---

## How to Run the Tests

```
python test_chatbot.py
```

All tests should show PASS.

---

## What You Can Ask the Bot

| Type this      | Bot will tell you about       |
| -------------- | ----------------------------- |
| hello          | Welcome message               |
| menu           | List of all options           |
| 1              | Products (shortcut key)       |
| 2              | Order tracking (shortcut key) |
| 3              | Return policy (shortcut key)  |
| 4              | Contact info (shortcut key)   |
| 5              | Exit (shortcut key)           |
| products       | What we sell and prices       |
| track my order | How to track your order       |
| return policy  | How to return items           |
| cancel order   | Cancellation process          |
| refund         | Refund timeline               |
| contact        | Phone, email, address         |
| thanks         | Acknowledgement               |
| bye            | End the chat                  |

---

## How the Bot Works (Simple Explanation)

```
You type a message
       |
       v
Step 1: CLEAN IT
  "Hello!!" becomes "hello"
       |
       v
Step 2: FIND INTENT (what do you want?)
  "hello" matches greeting keywords --> intent = greeting
       |
       v
Step 3: REPLY
  Look up greeting in RESPONSES dict --> print the reply
```

Three functions do all the work:

- `clean_input()` - removes punctuation, makes lowercase
- `detect_intent()` - matches keywords to find the topic
- `get_response()` - returns the reply for that topic

---

## How to Add a New Topic (Example: Payment Methods)

### Step 1 - Add keywords in the INTENTS dictionary:

```python
"payment": [
    "payment", "pay", "upi", "credit card", "debit card",
    "net banking", "cash on delivery", "cod"
],
```

### Step 2 - Add the reply in the RESPONSES dictionary:

```python
"payment": """
----- PAYMENT METHODS -----
We accept:
  - UPI (Google Pay, PhonePe, Paytm)
  - Credit / Debit Card
  - Net Banking
  - Cash on Delivery (COD)
""",
```

Done! No other changes needed.

---

## Future Improvements

1. Add Flask to make a web chat interface
2. Use NLTK for better word matching (stemming)
3. Connect to a database for real order tracking
4. Build a Telegram bot using the same logic
5. Add Hindi language support

---

## Tech Stack

- Language : Python 3.x
- Libraries : re, sys (both built-in, no install needed)
- Interface : Terminal / Command Line
- Concept : Rule-Based NLP (keyword matching)

---

## Author

Name : Chaitali
Course : BCA
College : KdK College of engineering, Nagpur
Year : 2026

---

## Viva Tips

Q: What is rule-based NLP?
A: The programmer manually writes rules (keywords) to understand what the user wants.
No data training is needed.

Q: Difference between rule-based and ML-based NLP?
A: Rule-based = Human writes rules. Fast, predictable, no data needed.
ML-based = Computer learns rules from data. Flexible but needs training data.

Q: What Python module did you use for matching?
A: The 're' module (Regular Expressions) for pattern matching.
