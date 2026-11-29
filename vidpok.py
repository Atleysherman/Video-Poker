import math
RANKS = "23456789TJQKA"    # position in this string = rank number
SUITS = "cdhs"             # position in this string = suit number
PAYOUTS=[0,1,2,3,4,6,9,25,50,800]
def parse_card(text):
    text = text.strip()                     # drop  spaces
    if len(text) != 2:
        print("bad card")
        return null
    rank = RANKS.index(text[0].upper())     # "A" → 12
    suit = SUITS.index(text[1].lower())     # "h" → 2
    return rank * 4 + suit                  # 12 * 4 + 2 = 50


def parse_hand(text):
    cards = [parse_card(t) for t in text.split()]   # split on spaces, parse each
    return cards

def print_card(card):
    return RANKS[card//4]+SUITS[card%4]

def summary(cards):
    rank_counts = [0] * 13                   
    suit_ranks = [[] for _ in range(4)] 
    for i in range(0,5):
        rank_counts[cards[i]//4]=rank_counts[cards[i]//4]+1
      
        suit_ranks[cards[i]%4].append(cards[i]//4)
    return(rank_counts, suit_ranks)


def check_straight(rank_counts):
    i=12
    while i>=4:
        v=0
        for x in range(i-4,i+1):
            if rank_counts[x]==1:
                v=v+1
        if v==5:
            return i
        i=i-1
    if rank_counts[0]==rank_counts[1]==rank_counts[2]==rank_counts[3]==rank_counts[12]==1:
        return 3

    return None

def check_flush(suit_ranks):
    empty_count=0
    full_count=0
    for suit in suit_ranks:
        if suit==[]:
            empty_count=empty_count+1
        else:
            full_count=full_count+empty_count
    if empty_count==3:
        return sorted(suit_ranks[full_count], reverse=True)      
    return None
                    
    
def all_pairs(rank_counts):
    result=[]
    for r in range(13):
        if rank_counts[r] > 0:
            result.append((rank_counts[r], r))
    result=sorted(result, reverse=True)
    counts= [g[0] for g in result]
    ranks= [g[1] for g in result]
    if counts==[4,1]:
        return(7, ranks)
    if counts==[3,2]:
        return(6, ranks)
    if counts==[3,1,1]:
        return(3, ranks)
    if counts==[2,2,1]:
        return(2, ranks)
    if counts==[2,1,1,1]:
        return(1, ranks)
    return(0,ranks)



def vidpok_rank(cards):
    summarized_hand=summary(cards)
    rank_counts=summarized_hand[0]
    suit_ranks=summarized_hand[1]
    pairs=all_pairs(rank_counts)
    if pairs[0]==1:
        if pairs[1][0]>=9:
            return 1
    elif pairs[0]>1:
        return pairs[0]
        
    straight=check_straight(rank_counts)
    flush=check_flush(suit_ranks)
    if flush and straight:
        if straight==12:
            return 9
        else: 
            return 8
    if flush:
        return 5
    if straight:
        return 4
    return 0

def hand_ev(cards):
    rank=vidpok_rank(cards)
    return(PAYOUTS[rank])

def swap1_ev(cards, card):
    ev=0
    held=[c for c in cards if c!=card]
    remaining = [c for c in range(52) if c not in cards]
    for i in remaining:
        ev=ev+hand_ev([i]+held)
    return ev/47.0

def best_swap1(cards, cv):
    ev=[cv,-1]

    for card in cards:
        cardswap=swap1_ev(cards, card)
        if cardswap>ev[0]:
            ev[0]=cardswap
            ev[1]=card
    return ev

def swap2_ev(cards, card1, card2):
    ev=0
    held=[c for c in cards if c!=card1 and c!=card2]
    remaining = [c for c in range(52) if c not in cards]

    for i in range (47):
        for z in range (i+1, 47):
            c1=remaining[i]
            c2=remaining[z]
            ev=ev+hand_ev([c1]+[c2]+held)
    return ev/(47*23.0)

def best_swap2(cards, cv):
    ev=[cv, -1,-1]
    for i in range (5):
        for x in range(i+1, 5):
            swapval=swap2_ev(cards, cards[i], cards[x])
            if swapval>ev[0]:
                ev[0]=swapval
                ev[1]=cards[i]
                ev[2]=cards[x]
    return(ev)
def swap3_ev(cards, card1, card2):
    ev=0
    held=[card1, card2]
    remaining = [c for c in range(52) if c not in cards]

    for i in range (47):
        for z in range (i+1, 47):
            for k in range (z+1, 47):
                c1=remaining[i]
                c2=remaining[z]
                c3=remaining[k]
                ev=ev+hand_ev([c1]+[c2]+[c3]+held)
    return ev/(47*46*45/6.0)

def best_swap3(cards, cv):
    ev=[cv, -1,-1]
    for i in range (5):
        for j in range(i+1,5):
                swapval=swap3_ev(cards, cards[i], cards[j])
                if swapval>ev[0]:
                    ev[0]=swapval
                    ev[1]=cards[i]
                    ev[2]=cards[j]
                    
    return(ev)

def swap4_ev(cards, card1):
    ev=0
    held=[card1]
    remaining = [c for c in range(52) if c not in cards]

    for i in range (47):
        for z in range (i+1, 47):
            for k in range (z+1, 47):
                for x in range (k+1, 47):
                    c1=remaining[i]
                    c2=remaining[z]
                    c3=remaining[k]
                    c4=remaining[x]
                    ev=ev+hand_ev([c1]+[c2]+[c3]+[c4]+held)
    return ev/(47*46*45*44/24.0)

def best_swap4(cards, cv):
    ev=[cv, -1]
    for i in range (5):
            swapval=swap4_ev(cards, cards[i])
            if swapval>ev[0]:
                ev[0]=swapval
                ev[1]=cards[i]
    return(ev)

def best_swap5(cards, cv):
    ev=0
    remaining = [c for c in range(52) if c not in cards]

    for i in range (47):
        for z in range (i+1, 47):
            for k in range (z+1, 47):
                for x in range (k+1, 47):
                    for y in range(x+1, 47):
                        c1=remaining[i]
                        c2=remaining[z]
                        c3=remaining[k]
                        c4=remaining[x]
                        c5=remaining[y]
                        ev=ev+hand_ev([c1]+[c2]+[c3]+[c4]+[c5])
    if (ev/math.comb(47, 5)>cv):
        return [ev/math.comb(47, 5)]
    return [cv]

def decision_maker(cards):
    count=0
    decision=[hand_ev(cards)]
    if decision[0]<best_swap1(cards, decision[0])[0]:
        decision=best_swap1(cards, decision[0])
        count=1
    if decision[0]<best_swap2(cards, decision[0])[0]:
        decision=best_swap2(cards, decision[0])
        count=2
    if decision[0]<best_swap3(cards, decision[0])[0]:
        decision=best_swap3(cards, decision[0])
        count=3
    if decision[0]<best_swap4(cards, decision[0])[0]:
        decision=best_swap4(cards, decision[0])
        count=4
    if decision[0]<best_swap5(cards, decision[0])[0]:
        decision=best_swap5(cards, decision[0])
        count=5
    return(decision, count)

def bestChoice(text):
    cards=parse_hand(text)
    result=decision_maker(cards)
    if result[1]==0:
        print("hold all")
        print(f"for an ev of {result[0][0]:.4f}")
    elif result[1]==1:
        print(f"swap only {print_card(result[0][1])}")
        print(f"for an ev of  {result[0][0]:.4f}")
    elif result[1]==2:
        print(f"swap only {print_card(result[0][1])} and {print_card(result[0][2])}")
        print(f"for an ev of {result[0][0]:.4f}")
    elif result[1]==3:
        print(f"keep only {print_card(result[0][1])} and {print_card(result[0][2])}")
        print(f"for an ev of {result[0][0]:.4f}")
    elif result[1]==4:
        print(f"keep only {print_card(result[0][1])}")
        print(f"for an ev of {result[0][0]:.4f}")
    else:
        print("swap all")
        print(f"for an ev of {result[0][0]:.4f}")

    


bestChoice("9d 5h 8s 2d 4c")









# Royal flush	800 
# Straight flush	50
# Four of a kind	25
# Full house	9
# Flush	6
# Straight	4
# Three of a kind	3
# Two pair	2
# Jacks or better	1

    
