# + will perform string concatenation (putting two strings together)
s1 = "Hello"
s2 = "Bye"
print(s1 + s2)
print(s2 + s1)
# add a space
print(s1 + " " + s2 + "!!")

# you can multiply a string by an integer
print(3*s2)
print(s1 + " " + s2 + 10*"!")

# we can iterate over a string using for
for c in s1:
    print(c)

# 1. do the same with while (superman)
# 2. i want the result to be hhhheeeelllllloooo (batman)


i = 0
while i < len(s1):
    print(s1[i])
    i += 1

s_new = ""
for c in s1:
    s_new = s_new + c*4
print(s_new)