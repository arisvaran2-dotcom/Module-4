# Module 4 - Question 1: Count Lines Not Starting with 'T'

count = 0
file = open("story.txt", "r")
for line in file:
    if line[0] != 'T':
        count = count + 1
file.close()

print("Number of lines not starting with 'T' =", count)
