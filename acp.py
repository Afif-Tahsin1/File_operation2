outputFile = open('UpdatedFile.txt', 'w')
inputFile = open('Reapeted.txt', 'r')
lines_checked_so_far = set()
print("Elementing duplicates lines...")
for line in inputFile:
    if line not in lines_checked_so_far:
        outputFile.write(line)
        lines_checked_so_far.add(line)
