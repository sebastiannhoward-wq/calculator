import csv
import sys

def compareData (output, expected):
    outputcsv = open(output, "r", newline="")
    outputcsv = list(csv.reader(outputcsv))

    expectedcsv = open(expected, "r", newline="")
    expectedcsv = list(csv.reader(expectedcsv))

    if outputcsv != expectedcsv:
        print("files do not match")
        expectedcsv.close()
        sys.exit(1)
    expectedcsv.close()


#1 is the normal csv file
file = "output.csv"
expectedFile= "expected1.csv"

compareData (file, expectedFile)

#2 is the mixed.csv file

file = "output2.csv"
expectedFile = "expected2.csv"

compareData (file, expectedFile)

sys.exit(0)