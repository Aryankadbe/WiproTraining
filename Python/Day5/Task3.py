def win_amount(cardsnum,cards):
    cards.sort()

    #product of two largest number cuz after sorting they will be at last
    product1= cards[-1]*cards[-2] 

    #product of smallest that is negative number cuz neagtive muliplication is positive
    product2= cards[0]*cards[1]

    if product1>=product2:
        return cards[-1]+cards[-2]
    else:
        return cards[0]+cards[1]
    

cardsnum=int(input("Enter number of cards:"))

# input() returns String
# input().slpit() returns list of strings
# map(int,...) converts each string to integer
# list(...) converts map object to list
cards= list(map(int,input("Enter values of cards:").split()))
print("Winning amount is:",win_amount(cardsnum,cards))