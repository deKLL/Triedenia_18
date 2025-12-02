# 18. cvicenie
# student: Denys Klymiv
# datum: 2.12.2025
import random

#ul7
def vymen(zoz, i, j):
    zoz[i], zoz[j] = zoz[j], zoz[i]

def bubble_sort(zoz):
    for i in range(len(zoz)):
        for j in range(len(zoz)-1-i):
            print(*zoz[:j], (zoz[j], zoz[j+1]), *zoz[j+2:])
            if zoz[j] > zoz[j+1]:
                vymen(zoz, j, j+1)

z = [1, 3, 5, 7, 9]
print("Bubble sort:")
bubble_sort(z)
print("Výsledok:", z)

###

def vymen(zoz, i, j):
    zoz[i], zoz[j] = zoz[j], zoz[i]

def min_sort(zoz):
    for i in range(len(zoz)-1):
        for j in range(i+1, len(zoz)):
            if zoz[i] > zoz[j]:
                vymen(zoz, i, j)
        print(*zoz[:i], [zoz[i]], *zoz[i+1:])
z = [1, 3, 5, 7, 9]
print("\nMin sort:")
min_sort(z)
print("Výsledok:", z)

###

def vymen(zoz, i, j):
    zoz[i], zoz[j] = zoz[j], zoz[i]

def insert_sort(zoz):
    print(zoz[0], '|', *zoz[1:])
    for i in range(1, len(zoz)):
        j = i
        while j > 0 and zoz[j-1] > zoz[j]:
            vymen(zoz, j-1, j)
            j -= 1
        print(*zoz[:i+1], '|', *zoz[i+1:])

z = [1, 3, 5, 7, 9]
print("\nInsert sort:")
insert_sort(z)
print("Výsledok:", z)

#ul9

def zisti(postupnost, vzost=True):
    it = iter(postupnost)     
    try:
        pred = next(it)  
    except StopIteration:
        return True           

    for prvok in it:
        if vzost:
            if pred > prvok: 
                return False
        else:
            if pred < prvok:  
                return False
        pred = prvok
    return True
print(zisti([1, 3, 3, 4]))
print(zisti(range(10)))
print(zisti(range(10), False))

#ul10
def bubble_sort2(zoz):
    for i in range(len(zoz)):
        for j in range(len(zoz) - 1 - i):
            prave1 = zoz[j].split()[-1]
            prave2 = zoz[j+1].split()[-1]

            if prave1 > prave2:
                zoz[j], zoz[j+1] = zoz[j+1], zoz[j]


z = ['Juraj Hrasko', 'Peter Botafogo', 'Juraj Janosik', 'Adam Sangala', 'Janko Hrasko']
bubble_sort2(z)
print(*z, sep='\n')

#ul11

def vymen(zoz, i, j):
    zoz[i], zoz[j] = zoz[j], zoz[i]

def min_sort_rev(zoz):
    for i in range(len(zoz) - 1):
        for j in range(i + 1, len(zoz)):
            if zoz[i] < zoz[j]:
                vymen(zoz, i, j)
import random

zz = [random.randrange(1000) for i in range(1000)]
szz = sorted(zz, reverse=True)

min_sort_rev(zz)
print(zz == szz)

#ul12

def utried1(veta):
    return ' '.join(sorted(veta.split()))

def utried2(veta):
    return ' '.join(sorted(veta.split(), reverse=True))

def utried3(veta):
    return ' '.join(sorted(veta.split(), key=lambda s: (len(s), s)))


print(utried1('kohutik jaraby nechod do zahrady'))
print(utried2('kohutik jaraby nechod do zahrady'))
print(utried3('jano ide z blavy do brna'))

#ul13

def najcastejsie(text):
    slova = text.split()
    freq = {}
    for slovo in slova:
        freq[slovo] = freq.get(slovo, 0) + 1
    top10 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]
    for slovo, pocet in top10:
        print(slovo, pocet)
najcastejsie(open('dobs.txt').read())
