# ============================================================
#   ShopEasy Customer Service Chatbot
#   Rule-Based NLP | BCA Internship Project
#   Run: python chatbot.py
#   Requires: Python 3.x only (no extra installs needed)
# ============================================================

import re   # built-in: for keyword matching
import sys  # built-in: for exit

# ============================================================
# SECTION 1 — RESPONSES
# All chatbot replies are stored here.
# To change any reply, just edit the text below.
# ============================================================

RESPONSES = {

    "greeting": """
Hello! Welcome to ShopEasy Customer Support.
I am your virtual assistant here to help you.
Type 'menu' to see all options or just ask your question!
""",

    "menu": """
========================================
         MAIN MENU - ShopEasy Bot
========================================
  1. Products      - what we sell
  2. Order Status  - track your order
  3. Returns       - refund & return policy
  4. Contact       - reach our team
  5. Exit          - end conversation
========================================
Type a number (1-5) or describe your query!
""",

    "product_info": """
----- PRODUCTS WE SELL -----

Electronics:
  - Smartphones    : starting Rs. 8,999
  - Laptops        : starting Rs. 32,999
  - Headphones     : starting Rs. 1,499
  - Smartwatches   : starting Rs. 3,999

Fashion:
  - Clothing       : starting Rs. 299
  - Footwear       : starting Rs. 499
  - Accessories    : starting Rs. 199

Home & Kitchen:
  - Appliances     : starting Rs. 999
  - Furniture      : starting Rs. 2,499

  Free delivery on orders above Rs. 499
  All products come with warranty
  Visit: www.shopeasy.com/products
""",

    "order_status": """
----- ORDER STATUS & TRACKING -----

To track your order:

Option 1 (Online):
  Visit: www.shopeasy.com/track
  Enter your Order ID (example: SE-123456)
  Enter your registered email address

Option 2 (Email):
  Email: support@shopeasy.com
  Mention your Order ID in the email

Option 3 (Call):
  Phone: 1800-123-4567
  Available Mon-Sat, 9 AM to 6 PM

Delivery Times:
  - Metro cities  : 2 to 3 business days
  - Other cities  : 4 to 6 business days
  - Remote areas  : 6 to 9 business days
""",

    "return_policy": """
----- RETURN & REFUND POLICY -----

We offer a 30-Day Return Policy!

You CAN return if:
  - Item is damaged or defective
  - Wrong item was delivered
  - Item is unused in original packaging

You CANNOT return:
  - Food or medicines
  - Custom / personalised items
  - Digital downloads

Refund Timeline:
  - UPI / Wallet  : within 24 hours
  - Debit Card    : 3 to 5 business days
  - Credit Card   : 5 to 7 business days

How to return:
  Step 1: Go to www.shopeasy.com/returns
  Step 2: Enter your Order ID
  Step 3: Select item and reason
  Step 4: Schedule free pickup

Help: Call 1800-123-4567
""",

    "contact_info": """
----- CONTACT INFORMATION -----

Phone (Toll-Free):
  1800-123-4567
  Monday to Saturday | 9 AM to 6 PM

Email:
  support@shopeasy.com
  (Reply within 24 hours)

Live Chat:
  www.shopeasy.com/chat
  Available 24 x 7

Office Address:
  ShopEasy Pvt. Ltd.
  42, Tech Park, Baner Road
  Pune - 411045, Maharashtra

Website   : www.shopeasy.com
Facebook  : facebook.com/shopeasy
Instagram : @shopeasy_official
""",

    "thanks": """
You are welcome!
Is there anything else I can help you with?
Type 'menu' to see all options or 'bye' to exit.
""",

    "goodbye": """
Thank you for contacting ShopEasy!
Have a wonderful day. See you soon!
""",

    "unknown": """
Sorry, I did not understand that.

You can try typing:
  - 'menu'     to see all options
  - 'products' for product details
  - 'order'    to track your order
  - 'return'   for return/refund info
  - 'contact'  to reach our team
  - 'bye'      to end the chat

Or call us: 1800-123-4567
"""
}

# ============================================================
# SECTION 2 — INTENT PATTERNS
# Each intent has a list of keywords.
# If the user types any of these words, that intent is matched.
# ============================================================

INTENTS = {

    # checked first so "cancel order" lands here, not in order_status
    "return_policy": [
        "return", "refund", "exchange", "cancel", "cancellation",
        "send back", "money back", "replace", "replacement",
        "damaged", "defective", "wrong item", "wrong product", "policy"
    ],

    "greeting": [
        "hello", "hi", "hey", "good morning", "good afternoon",
        "good evening", "good day", "howdy", "what's up", "whats up", "greetings"
    ],

    "goodbye": [
        "bye", "goodbye", "see you", "see ya", "take care",
        "quit", "exit", "farewell", "see you later"
    ],

    "menu": [
        "menu", "help", "options", "what can you do", "services",
        "features", "start", "what do you offer"
    ],

    "product_info": [
        "product", "products", "item", "items", "what do you sell",
        "catalogue", "catalog", "shop", "purchase", "buy",
        "price", "prices", "cost", "how much", "specification"
    ],

    "order_status": [
        "order", "track", "tracking", "where is my", "delivery",
        "shipping", "shipment", "dispatched", "when will", "arrive",
        "arrival", "status", "arrived"
    ],

    "contact_info": [
        "contact", "phone", "email", "address", "location",
        "support", "reach", "call", "speak", "talk",
        "human", "agent", "representative", "customer care", "office"
    ],

    "thanks": [
        "thank", "thanks", "thank you", "thx", "ty",
        "appreciated", "awesome", "great", "perfect"
    ],
}

# ============================================================
# SECTION 3 — NLP ENGINE
# Three simple functions that power the whole chatbot.
# ============================================================

def clean_input(text):
    """
    Step 1: Clean the user's text.
    - Make it lowercase
    - Remove punctuation like ! ? . ,
    Example: "Hello!!" becomes "hello"
    """
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)  # remove all non-word characters
    return text


def detect_intent(user_input):
    """
    Step 2: Find what the user wants (the 'intent').
    - Clean the input first
    - Check if any keyword from INTENTS is in the text
      using word boundaries so 'hi' doesn't match 'shipping'
    - Return the matched intent name
    - Return 'unknown' if nothing matches
    """
    cleaned = clean_input(user_input)

    for intent_name, keywords in INTENTS.items():
        for keyword in keywords:
            # \b means word boundary — prevents 'hi' matching inside 'shipping'
            pattern = r"\b" + re.escape(keyword) + r"\b"
            if re.search(pattern, cleaned):
                return intent_name

    return "unknown"


def get_response(intent):
    """
    Step 3: Return the reply for a given intent.
    Looks up the RESPONSES dictionary.
    """
    return RESPONSES.get(intent, RESPONSES["unknown"])


# ============================================================
# SECTION 4 — MENU NUMBER HANDLING
# Let users type 1, 2, 3, 4, 5 as shortcut for menu options
# ============================================================

MENU_MAP = {
    "1": "product_info",
    "2": "order_status",
    "3": "return_policy",
    "4": "contact_info",
    "5": "goodbye",
}


# ============================================================
# SECTION 5 — MAIN CHAT LOOP
# This is where the conversation happens.
# ============================================================

def run():
    """Start and run the chatbot in the terminal."""

    # --- Welcome Banner ---
    print()
    print("=" * 50)
    print("    ShopEasy Customer Service Chatbot")
    print("    Type 'menu' to start | 'bye' to exit")
    print("=" * 50)
    print()

    # Show greeting automatically when bot starts
    print("[Bot]:", RESPONSES["greeting"])

    # Keep chatting until user says bye
    while True:

        # Get user input
        try:
            user_input = input("[You]: ").strip()
        except (KeyboardInterrupt, EOFError):
            # Handle Ctrl+C gracefully
            print("\n[Bot]: Goodbye! Have a nice day.")
            break

        # Ignore empty input
        if not user_input:
            print("[Bot]: Please type something. Try 'menu' for options.\n")
            continue

        # Check if user typed a menu number (1-5)
        if user_input in MENU_MAP:
            intent = MENU_MAP[user_input]
        else:
            # Otherwise detect intent from the text
            intent = detect_intent(user_input)

        # Get the reply
        reply = get_response(intent)

        # Show the reply
        print("[Bot]:", reply)

        # End the loop if intent is goodbye
        if intent == "goodbye":
            break

    print("Session ended. Goodbye!\n")


# ============================================================
# SECTION 6 — ENTRY POINT
# This runs when you type: python chatbot.py
# ============================================================

if __name__ == "__main__":
    run()