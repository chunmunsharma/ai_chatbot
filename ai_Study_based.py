#mini ai chatbot  // rule based chatbot



import datetime
import time
name = input("Welcome , enter your name:")
presentHour = datetime.datetime.now().hour
if 5 <= presentHour<=11:
    print("good morning" , name)
elif 11 <= presentHour <= 17:
    print("good afternoon" , name)
elif 17 <= presentHour <= 21:
    print("good evening" , name)
else:
    print("goodnight" , name)
    
print("Namaste! welcome to the ai chatbot")
print("you can ask me basic question , Type 'bye' to exit from the bot")




#chatbot memory creation [ dictionary of responses]

responses = {
    "hello" : "Hi , welcome , how can I help you?",
    "how are you": "I am very fine . Thankyou",
    "who are you": "I am smart ai chatbot.",
    
    "motivate me": "keep goinng . every bug of your project makes you a better developer.",
    "happy": "great to hear that.",
# Emotion keywords

    "good": "Glad to hear that! What's making your day go well?",
    "sad": "I am sorry to hear that. Remember that tough times don't last forever.",
    "bad": "I'm here for you. Take a deep breath, things will get better.",
    "tired": "Make sure to take a break and get some rest!"
    
}
def getResponseOfBot(userQuestion): 
    userQuestion = userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "i am sorry , i don't understand your question"

#take user input and respond accordingly

while True:
    userInput = input("please ask your question:")

    if "bye" in userInput.lower():
        print("bot responses : goodbye ! have a great day!")
        break
    
    
    # 2. Added delay right before the bot answers
    print("Bot is thinking...")
    time.sleep(1)  # Pauses execution for exactly 1 second
    reply = getResponseOfBot(userInput)
    print("Bot Response:", reply)