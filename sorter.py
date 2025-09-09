import random
pos_li = []
desiredlength = 1000
desiredrange = 1000

def linearsearch(li,find):
    found = False
    for i in range(len(li)):
        if li[i] == find:
            found = True
    return found

def checkifsorted(li):
    issortednum = 0
    counter = 0
    issorted = False
    try: 
        while issortednum < len(li) and counter < len(li)-1:
            if li[counter] < li[counter+1]:
                issortednum += 1
            counter = counter+1
        if issortednum == len(li)-1:
            issorted = True
    except IndexError:
        issorted = False
    return issorted

#gen 100 unique num
def uniquenumgen(length,desiredrange):
    qty = 0
    num_li=[]
    while qty < length:
        tempnum = random.randint(1,desiredrange)
        if linearsearch(num_li,tempnum) == False:
            num_li.append(tempnum)
            qty += 1
    return num_li

#sorting the numbers themselves
def sortnum(li):
    counter = 0
    state = False
    while state == False:
        if li[counter] > li[counter+1]:
            temp = li[counter]
            li[counter]=li[counter+1]
            li[counter+1] = temp
        counter+= 1
        if counter > len(li)-2:
            counter = 0
            state = checkifsorted(li)
    return li

print(sortnum(uniquenumgen(desiredlength,desiredrange)))



