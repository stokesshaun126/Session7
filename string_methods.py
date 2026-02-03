print(dir(""))
print(help("bob".capitalize))
print("bob".capitalize())
print("jSskjfnskjdfKJNFJ 124234!!!!".capitalize())

s = "Hello World"
print(s.upper())
print(s.lower())

print(s.center(50, "*"))


# fake Xmas tree
for i in range (10):
    s = "*"*(2*i+1)
    print(s.center(50))
for i in range (4):
    print("|||".center(50))

# find, finds the position of substring
s = "i see a cat. the cat is black. cats are nice"
print(s.find("cat")) # 8 is the first occurrence
print(s.find("dog")) # -1 when it cant find
print(s.find("cat", 10)) # to find the second cat, set start after the first occurrence
pos = 0
while True:
    pos = s.find("cat", pos)
    if pos == -1: # we cant find it
        break
    print(f"cat on position {pos}")
    pos += 1
print(s.count("cat"))
print(s.replace("cat", "dog"))


