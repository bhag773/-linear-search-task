nlist=[1, 4, 6, 3, 5, 7, 5]
found = True
search_term = int(input("Enter the search term: "))

for x in range(len(nlist)):
    if search_term == nlist[x]:
        found = False

   


if found == False:
    print("Found data item")
else:
    print("Data item not found")

