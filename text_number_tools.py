#Text and Number tools Project
#Function 1:Count Words
def word_count(sentence):
    words=sentence.split()
    return len(words)
#Function 2:Find the longest word
def longest_word(sentence):
    words=sentence.split()
    if not words:
        return "No words found"

    return max(words, key=len)
#Function 3:Reverse the sentence
def reverse_sentence(sentence):
    return sentence[::-1]
#Function 4:Check Prime number
def is_prime(number):
    if number<=1:
        return False
    for i in range(2,number):
        if number%i==0:
            return False
    return True
#Main Program:Get input from the user
print("*****TEXT AND NUMBER TOOLS*****")
sentence=input("\nEnter a sentence:")
number=int(input("Enter a number:"))
#Display results
print("*****RESULTS*****")
print("Word Count:",word_count(sentence))
print("Longest Word:",longest_word(sentence))
print("Reversed Word:",reverse_sentence(sentence))

if is_prime(number):
    print(number,"is a prime number.")
else:
    print(number,"is not a prime number.")

print("***********PROGRAM COMPLETED************")