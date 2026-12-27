'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

import re

DELTA = {("q0", "m"): "q1", ("q1", "a"): "q2", ("q2", "r"): "q3",
         ("q3", "m"): "q1", ("q3", "e"): "q4"}
PATTERN = re.compile(r"mar(?:mar)*e")


def run_dfa(word):
    state = "q0"
    for symbol in word:
        state = DELTA.get((state, symbol), "qd")
    return state == "q4"


def run_regex(word):
    return PATTERN.fullmatch(word) is not None


def run_pda(word):
    state, stack = "q0", ["$"]          # the start move pushes $
    for symbol in word:
        top = stack[-1] if stack else ""
        if state in ("q0", "q3") and symbol == "m":
            stack.append("M")
            state = "q1"
        elif state == "q1" and symbol == "a" and top == "M":
            state = "q2"
        elif state == "q2" and symbol == "r" and top == "M":
            stack.pop()
            state = "q3"
        elif state == "q3" and symbol == "e" and top == "$":
            stack.pop()
            state = "q4"
        else:
            return False
    return state == "q4" and not stack


def reply_to(text):
    words = set(re.findall(r"\w+", text.lower()))
    if words & {"hello", "hi", "مرحبا", "السلام"}:
        return "Hello! How can I help you?"
    if words & {"price", "cost", "سعر", "السعر"}:
        return "Please tell me which item you are asking about."
    return "I received your message. Can you tell me more?"


def chat():
    state, word = "q0", ""
    print("Type a message, or 'exit' to end the conversation.")
    while state != "q4":
        text = input("You: ").strip()
        if not text:
            continue
        if text.lower() == "exit":
            if (state, "e") not in DELTA:
                print("Bot: Send at least one message before ending.")
                continue
            state, word = DELTA[(state, "e")], word + "e"
        else:
            for symbol in "mar":
                state, word = DELTA[(state, symbol)], word + symbol
                print(f"  [{symbol} -> {state}]")
            print("Bot:", reply_to(text))
    print(f"Conversation ended. Input = {word}, accepted = {run_dfa(word)}")


if __name__ == "__main__":
    chat()
