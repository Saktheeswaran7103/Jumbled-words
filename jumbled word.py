import random
def choose():
    words=('computer','science','coding','python','volleyball','roshan', 'anbu','psna','college','rain', 'lovely')
    pick=random.choice(words)
    return pick
def jumble(word):
    jumbled= "" .join(random.sample(word,len(word)))
    return jumbled

def play():
    p1name=(input("Please enter your name: "))
    p2name=(input("Please enter your name: "))
    pp1=0
    pp2=0
    turn=len(str(p1name))
    while(1):
        picked_word=choose()
        qn=jumble(picked_word)
        print(qn)
        if turn%2==0:
            print(p1name,"its your turn:")
            ans=input("whats in your mind : ")
            if ans==picked_word:
                pp1=pp1+1
                print(p1name,"you scored",pp1)
            else:
                print("better luck next time, i thought", picked_word)
            c=int(input("press 1 to continue and 0 to exit"))
            if c==0:
                print("thankyou",p1name,p2name,pp1,pp2)
                break
        else:
            print(p2name,"its your turn:")
            ans=input("whats in your mind : ")
            if ans==picked_word:
                pp2=pp2+1
                print(p2name,"you scored",pp2)
            else:
                print("better luck next time, i thought", picked_word)
            c=int(input("press 1 to continue and 0 to exit"))
            if c==0:
                print("thankyou",p1name,p2name,pp1,pp2)
                break
play()

