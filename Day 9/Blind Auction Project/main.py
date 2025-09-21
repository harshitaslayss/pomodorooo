# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

import art
print(art.logo)
auction_bid= {}
choice="yes"

def enter_value():
    name= input("Enter bidder's name: ")
    price= input("Enter bidding value: $")
    auction_bid[name]= price

continue_bidding= True
while continue_bidding:
    enter_value()
    choice = input("Do you wish to add another bidder? (yes/no): ")

    if choice.lower() == "yes":
        print("\n" * 100)

    elif choice.lower()== "no":
        continue_bidding== False
        winner= ""
        highest_bid = 0
        for name in auction_bid:
            bid_amt= int(auction_bid[name])
            if bid_amt > highest_bid:
                highest_bid= bid_amt
                winner= name
        print(f"{winner} has the highest bid at ${highest_bid}")









