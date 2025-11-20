# tuple with 6 items
travel_bag=('shirt','socks','toothbrush','shoes','sunglasses','hat')

#2 prints 2nd and 4th items
print('second item',travel_bag[1])
print('fourth item',travel_bag[3])

#3 checks if shoes are in the bag
if'shoes'in travel_bag:
    print('Lets walk')
else:
    print('You forgot your shoes')

    #4 New tuple with 3 essentials
    essentials=('phone','wallet','keys')

    #5 combine into 1 bag
    final_bag = travel_bag + essentials

    #6 totals items in bag
    print(len(final_bag))

    #7 last item in bag
    print(final_bag[-1])