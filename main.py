from textblob import TextBlob

#bu çalışmada girdiniz üzerinden Doğal Dil İşleme (NLP) yöntemleriyle
#duygu analizi (Pozitif / Negatif) gerçekleştirilecektir.
#örnekler:

sentence_list = ["Python is the best programming language ever.",
                 "I like Python, but it's not that good.",
                 "Python is a high-level, general-purpose programming language.",
                 "I don't like Python, but it's not that bad.",
                 "Python is the worst programming language ever."]

result_example = []

for sentence in sentence_list:
    result = TextBlob(sentence)
    result_example.append(result.sentiment.polarity)

print("Here is a list of example sentences: \n")

for sentence in sentence_list:
    print(sentence)

print("\nAnd these are the results: \n")
for result in result_example:
    if(result > 0):
        print("Positive")
    elif (result < 0):
        print("Negative")
    else:
        print("Neutral")

user_sentence = input("\nYou can try your sentences too! Go ahead: ")
user_analysis = TextBlob(user_sentence)
if user_analysis.sentiment.polarity > 0:
    print("Your sentence is positive.")
elif user_analysis.sentiment.polarity < 0:
    print("Your sentence is negative.")
else:
    print("Your sentence is neutral.")

while True:
    choice = input("Do you want to try again? (Y/N): ")
    if choice == "Y":
        user_sentence = input("Enter your sentence: ")
        user_analysis = TextBlob(user_sentence)
        if user_analysis.sentiment.polarity > 0:
            print("Your sentence is positive.")
        elif user_analysis.sentiment.polarity < 0:
            print("Your sentence is negative.")
        else:
            print("Your sentence is neutral.")
    elif choice == "N":
        print("Goodbye!")
        break
    else:
        print("Invalid input. Try again.")