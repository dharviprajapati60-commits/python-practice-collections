sentence=input("Enter a sentence=")

words=sentence.split()
freq={}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1

print("\n word frequency=")
for word,count in freq.items():
    print(word,":",count)   