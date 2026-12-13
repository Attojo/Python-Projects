def DecimalToBinary(n):
    n=int(n)
    bin=''
    while(n!=0):
        a=n%2
        n=n//2
        bin=str(a)+bin

    return int(bin)

def BinaryToDecimal(n):
    dec=0
    c=len(n)-1
    l=len(n)
    for i in range(0,l):
        dec=dec+int(n[0])*2**c
        n=n[1:]
        c=c-1

    return dec


ui=input('Enter    1 to convert Binary to Gray code\n \t 2 to convert Gray to Binary\n \t 3 to convert Decimal to Gray: ')
if ui=='1' or '3':
    bin=input('Enter number: ')
    if ui =='3':
        bin=str(DecimalToBinary(bin))
    gray=bin[0]
    for i in range(0,len(bin)-1):
        if bin[i] == bin [i+1]:
            gray=gray+'0'

        else:
            gray=gray+'1'

    print('Gray code is:',gray)
    print('Gray code converted to decimal is:',BinaryToDecimal(gray))

elif ui=='2':
    gray=input('Enter gray code: ')
    bin=gray[0]
    for i in range(0, len(gray)-1):
        if bin[i]==gray[i+1]:
            bin=bin+'0'

        else:
            bin=bin+'1'

    print('Binary number is:', bin)
    print('Binary converted to decimal is:',BinaryToDecimal(bin))

else:
    print('Invalid Input')