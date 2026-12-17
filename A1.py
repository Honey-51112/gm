#Room Vacum Cleaner

room = {"A":"Dirty","B":"Dirty"}
location = "A"
cleaned = 0

for steps in range(1,5):
    status = room[location]
    if status =="Dirty":
        action = "SUCK"
        room[location] = "Cleaned"
        cleaned += 1
    elif  location =="A" :
        action = "Right"
        location = "B"
    else:
        action ="LEFT"
        location = "A"
    print("Steps :",steps," Action : " ,action)

print("Final rooms :" , room)
print("Room cleaned :", cleaned)