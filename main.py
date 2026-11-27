#Search Engine


#text processing
import string
from nltk.stem import PorterStemmer 
a = input("Enter a String: ")
token = []
table = str.maketrans('','',string.punctuation)
ps = PorterStemmer()

a = a.lower().translate(table).strip(" ")
token = a.split()

for x in range(0,len(token)):
    token[x] = ps.stem(token[x]) 

print(token)
