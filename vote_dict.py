candidates={}

n=int(input("Enter numbers of candidates="))

for i in range(n):
    name=input("Enter candidates name=")
    candidates[name]=0

    voters=int(input("\n enter number of voters="))

    for i in range(voters):
        vote=input("Enter your vote (candidates name)=")
        if vote in candidates:
            candidates[vote]+=1
            print("vote counted")
        else:
            print("invalid candidates")

print("\n----voting details----")  

for name,vote in candidates.items():
    print(name,":",vote)
    
winner=max(candidates,key=candidates.get)
print("\nwinner is:",winner)