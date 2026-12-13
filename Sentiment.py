import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f'{Fore.CYAN} Hello I am an AI{Style.RESET_ALL}')

username = input("What is your name").strip()


if not username:
    username = "Mystery Agent"

conversation = []

print(f"hello {username} please tell me your sentence for sentiment analysis")

while True:
    userinput = input("Enter your sentence or type quit to leave").strip()

    if not userinput:
        print("Enter a valid sentence")
        continue

    if userinput == "quit":
        print("BYE")
        break

    if userinput == "reset":
        conversation.clear()
        print("The history is cleared")
        continue 

    polarity = TextBlob(userinput).sentiment.polarity
    
    if polarity > 0.25:
        sentimenttype = "Positive"

    elif polarity < -0.25:
        sentimenttype = "Negative"

    else:
        sentimenttype = "Neutral"

    conversation.append((userinput, sentimenttype, polarity))    

    print(f"Sentiment Analysis Result: {sentimenttype} (Polarity: {polarity})")

        