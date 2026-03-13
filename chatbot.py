import re
import random
from datetime import datetime

class AIChatbot:
    def __init__(self, name="AI Assistant"):
        self.name = name
        self.user_name = None
        self.conversation_history = []
        
        self.jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "What do you call a fake noodle? An impasta!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "I told my computer I needed a break, and now it won't stop sending me vacation ads!",
            "Why don't eggs tell jokes? They'd crack each other up!"
        ]
        
    def process_input(self, user_input):
        text = user_input.lower()
        self.conversation_history.append(("You", user_input))
        
        # Check for exit first
        if any(word in text for word in ['bye', 'goodbye', 'exit', 'quit']):
            return "goodbye"
        
        # Greetings
        if any(word in text for word in ['hi', 'hello', 'hey', 'greetings']):
            return self.greet()
        
        # How are you
        elif 'how are you' in text:
            return self.how_are_you()
        
        # Name related
        elif 'your name' in text:
            return f"My name is {self.name}!"
        
        elif 'my name is' in text:
            parts = user_input.split('my name is')
            if len(parts) > 1:
                self.user_name = parts[1].strip().split()[0]
                return f"Nice to meet you, {self.user_name}!"
            return "Nice to meet you!"
        
        elif "i am" in text and len(text) < 20:
            parts = user_input.split('i am')
            if len(parts) > 1:
                self.user_name = parts[1].strip().split()[0]
                return f"Hello {self.user_name}! Great to meet you!"
        
        # Jokes
        elif any(word in text for word in ['joke', 'funny', 'laugh']):
            return random.choice(self.jokes)
        
        # Time
        elif 'time' in text:
            return f"The current time is {datetime.now().strftime('%I:%M %p')}"
        
        # Date
        elif 'date' in text:
            return f"Today's date is {datetime.now().strftime('%B %d, %Y')}"
        
        # Calculations
        elif 'calculate' in text or any(op in text for op in ['+', '-', '*', '/']):
            return self.calculate(text)
        
        # Help
        elif 'help' in text or 'what can you do' in text:
            return self.show_help()
        
        # Thanks
        elif any(word in text for word in ['thanks', 'thank you']):
            return "You're welcome! 😊"
        
        # Default response
        else:
            return self.default_response()
    
    def greet(self):
        greetings = [
            f"Hello! I'm {self.name}. How can I help you today?",
            f"Hi there! Great to see you!",
            f"Hey! What's on your mind?"
        ]
        return random.choice(greetings)
    
    def how_are_you(self):
        responses = [
            "I'm doing great, thanks for asking!",
            "I'm functioning at 100%! How about you?",
            "All systems operational and ready to chat!"
        ]
        return random.choice(responses)
    
    def calculate(self, text):
        try:
            expression = re.sub(r'[^0-9+\-*/.]', '', text)
            if expression:
                result = eval(expression)
                return f"The result is: {result}"
            else:
                return "I couldn't find a calculation. Try something like '5 + 3'"
        except:
            return "Sorry, I couldn't calculate that. Try something like '5 + 3'"
    
    def show_help(self):
        return """
🤖 I can help you with:
━━━━━━━━━━━━━━━━━━━━━━
🗣️  General conversation (hello, how are you)
😂 Telling jokes (say 'tell me a joke')
🧮 Simple math (try '5 + 3')
⏰ Current time and date
📝 Remembering your name
👋 Friendly chat

Just type naturally and I'll respond!
━━━━━━━━━━━━━━━━━━━━━━"""
    
    def default_response(self):
        responses = [
            "That's interesting! Tell me more.",
            "I see. What else would you like to talk about?",
            "Hmm, that's fascinating! Go on...",
            "Really? Tell me more about that!",
            "Interesting perspective!"
        ]
        
        if self.user_name:
            return f"{self.user_name}, {random.choice(responses).lower()}"
        
        return random.choice(responses)
    
    def chat(self):
        print("\n" + "="*50)
        print(f"🤖 {self.name} - AI Chatbot".center(50))
        print("="*50)
        print("Type 'help' to see what I can do")
        print("Type 'quit' to exit")
        print("-"*50)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    continue
                
                response = self.process_input(user_input)
                
                if response == "goodbye":
                    farewell = f"Goodbye {self.user_name if self.user_name else 'friend'}! Have a great day! 👋"
                    print(f"\n🤖 {self.name}: {farewell}")
                    
                    print("\n" + "="*50)
                    print("📊 Conversation Summary")
                    print(f"Total messages: {len(self.conversation_history)//2}")
                    if self.user_name:
                        print(f"User name: {self.user_name}")
                    print("="*50)
                    
                    save = input("\n💾 Save this conversation? (yes/no): ").strip().lower()
                    if save in ['yes', 'y']:
                        filename = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                        with open(filename, 'w') as f:
                            f.write(f"Chat with {self.name}\n")
                            f.write("="*50 + "\n")
                            for speaker, message in self.conversation_history:
                                f.write(f"{speaker}: {message}\n")
                        print(f"✅ Saved to {filename}")
                    break
                
                print(f"\n🤖 {self.name}: {response}")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Thanks for chatting!")
                break

if __name__ == "__main__":
    print("\n" + "🌟"*20)
    print("WELCOME TO YOUR AI CHATBOT")
    print("🌟"*20)
    
    bot_name = input("\nName your chatbot: ").strip()
    if not bot_name:
        bot_name = "AI Assistant"
    
    chatbot = AIChatbot(bot_name)
    chatbot.chat()
