# ============================================================
#   test_chatbot.py  —  Run tests without any extra library
#   Run: python test_chatbot.py
# ============================================================

import sys
import os

# Make sure Python can find chatbot.py in the same folder
sys.path.insert(0, os.path.dirname(__file__))

from chatbot import clean_input, detect_intent, get_response

# ---- Simple test runner (no pytest needed) ----

passed = 0
failed = 0

def test(description, got, expected):
    global passed, failed
    if got == expected:
        print(f"  PASS  {description}")
        passed += 1
    else:
        print(f"  FAIL  {description}")
        print(f"        Expected : {expected}")
        print(f"        Got      : {got}")
        failed += 1


print()
print("=" * 50)
print("   Running Tests for ShopEasy Chatbot")
print("=" * 50)
print()

# ---- Test 1: clean_input ----
print("[ clean_input tests ]")
test("Converts to lowercase",      clean_input("HELLO"),     "hello")
test("Removes exclamation mark",   clean_input("hello!"),    "hello")
test("Strips spaces",              clean_input("  hi  "),    "hi")
test("Removes question mark",      clean_input("how much?"), "how much")
print()

# ---- Test 2: Greetings ----
print("[ Greeting intent ]")
test("hello",        detect_intent("hello"),        "greeting")
test("hi",           detect_intent("hi"),           "greeting")
test("Hey there",    detect_intent("Hey there"),    "greeting")
test("good morning", detect_intent("good morning"), "greeting")
print()

# ---- Test 3: Goodbye ----
print("[ Goodbye intent ]")
test("bye",      detect_intent("bye"),      "goodbye")
test("exit",     detect_intent("exit"),     "goodbye")
test("quit",     detect_intent("quit"),     "goodbye")
test("see you",  detect_intent("see you"),  "goodbye")
print()

# ---- Test 4: Menu ----
print("[ Menu intent ]")
test("menu",    detect_intent("menu"),    "menu")
test("help",    detect_intent("help"),    "menu")
test("options", detect_intent("options"), "menu")
print()

# ---- Test 5: Products ----
print("[ Product intent ]")
test("what do you sell",  detect_intent("what do you sell"),  "product_info")
test("buy laptop",        detect_intent("buy laptop"),        "product_info")
test("how much does it cost", detect_intent("how much does it cost"), "product_info")
test("show me products",  detect_intent("show me products"),  "product_info")
print()

# ---- Test 6: Order Status ----
print("[ Order Status intent ]")
test("track my order",     detect_intent("track my order"),     "order_status")
test("where is my order",  detect_intent("where is my order"),  "order_status")
test("shipping status",    detect_intent("shipping status"),     "order_status")
test("delivery",           detect_intent("delivery"),            "order_status")
print()

# ---- Test 7: Return Policy ----
print("[ Return Policy intent ]")
test("return policy",   detect_intent("return policy"),   "return_policy")
test("refund",          detect_intent("refund"),           "return_policy")
test("cancel order",    detect_intent("cancel order"),     "return_policy")
test("damaged product", detect_intent("damaged product"),  "return_policy")
test("exchange item",   detect_intent("exchange item"),    "return_policy")
print()

# ---- Test 8: Contact Info ----
print("[ Contact intent ]")
test("contact",        detect_intent("contact"),         "contact_info")
test("phone number",   detect_intent("phone number"),    "contact_info")
test("email address",  detect_intent("email address"),   "contact_info")
test("talk to agent",  detect_intent("talk to agent"),   "contact_info")
print()

# ---- Test 9: Thanks ----
print("[ Thanks intent ]")
test("thanks",     detect_intent("thanks"),     "thanks")
test("thank you",  detect_intent("thank you"),  "thanks")
test("awesome",    detect_intent("awesome"),    "thanks")
print()

# ---- Test 10: Unknown ----
print("[ Unknown / fallback intent ]")
test("purple elephant", detect_intent("purple elephant"), "unknown")
test("asdfghjkl",       detect_intent("asdfghjkl"),       "unknown")
test("xyz random",      detect_intent("xyz random"),       "unknown")
print()

# ---- Test 11: Responses not empty ----
print("[ Response content tests ]")
test("Greeting has content",       len(get_response("greeting")) > 10,      True)
test("Menu has content",           len(get_response("menu")) > 10,          True)
test("Order has track info",       "track" in get_response("order_status").lower(), True)
test("Return mentions 30 days",    "30" in get_response("return_policy"),   True)
test("Contact has phone number",   "1800" in get_response("contact_info"),  True)
test("Product has price",          "Rs." in get_response("product_info"),   True)
print()

# ---- Summary ----
print("=" * 50)
print(f"  TOTAL: {passed + failed} tests")
print(f"  PASSED: {passed}")
print(f"  FAILED: {failed}")
print("=" * 50)
print()

if failed == 0:
    print("  All tests passed! Chatbot is working correctly.")
else:
    print("  Some tests failed. Check the output above.")
print()