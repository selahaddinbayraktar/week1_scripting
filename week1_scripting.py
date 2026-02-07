import random
r1= random.randint(1,6)
r2= random.randint(1,6)

print(r1)
print(r2)

if r1%2==0 and r2%2==0:
    print("Fenerbahçe kazanır")
elif r1&2==1 and r2%2==1:
    print("Galatasaray kazanır.")
else:
    print("berabere")