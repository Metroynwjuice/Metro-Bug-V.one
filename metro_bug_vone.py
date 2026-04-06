import pywhatkit as kit
import webbrowser
import time

# Metro Bot Vone – Legal WhatsApp Auto-Reply Bot
# For personal/educational use only

print("🤖 Metro Bot Vone – Starting...")
print("Make sure WhatsApp Web is open and logged in.\n")

# Phone number with country code (YOUR number for testing)
my_number = "+1234567890"  # CHANGE THIS

# Custom replies based on keywords
responses = {
    "hello": "Hello! This is Metro Bot Vone 🤖. How can I help?",
    "hi": "Hi there! 👋 Type 'help' to see what I can do.",
    "help": "I can reply to: hello, hi, time, joke, thanks, bye",
    "time": "Check your device clock — I don't have a clock yet! 🕒",
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
    "thanks": "You're welcome! 😊",
    "bye": "Goodbye! Send 'hello' anytime to wake me up."
}

print("Bot is ready! Send a message to yourself or a friend who agreed to test.")
print("Type 'stop' in the console to exit.\n")

# Main loop – listens for manual trigger (safe & legal)
while True:
    user_input = input("You: ").strip().lower()
    
    if user_input == "stop":
        print("Metro Bot Vone shutting down. Goodbye!")
        break
    
    # Check for keyword matches
    reply = None
    for keyword in responses:
        if keyword in user_input:
            reply = responses[keyword]
            break
    
    if reply:
        print(f"Metro Bot Vone: {reply}")
        # Send reply via WhatsApp Web (opens new tab each time)
        kit.sendwhatmsg_instantly(my_number, reply, wait_time=15)
        print("✓ Reply sent via WhatsApp Web\n")
    else:
        print("Metro Bot Vone: I didn't understand that. Type 'help' for options.\n")
