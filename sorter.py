import random
pos_li = []
desiredlength = 10
desiredrange = 10

def linearsearch(li,find):
    found = False
    for i in range(len(li)):
        if li[i] == find:
            found = True
    return found

def checkifsorted(li):
    issortednum = 1
    counter = 0
    issorted = False
    try: 
        while issortednum < len(li) and li[len(li)-1] > li[len(li)-2] and counter < len(li)-1: #-1 and -2 in order to comply with index starting at 0 rather than 1 like how the length function counts
            if li[counter] < li[counter+1]:
                issortednum += 1
            if issortednum == len(li):
                issorted = True
            counter = counter+1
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
def sortit(li):
    print(1)
    counter = -1
    temp= 0
    while checkifsorted(li) == False:
        if li[counter] > li[counter+1]:
            temp = li[counter+1]
            li[counter+1] = li[counter]
            li[counter] = temp
        if counter > len(li)-2:
            counter = -1
    return(li)


print(checkifsorted(uniquenumgen(desiredlength,desiredrange)))
print(sortit([1,2,4,3,5,6]))


