# TIC-TAC-TOE trial
import random

print("TIC-TAC-TOE\n")
print("Use matrix coordinates, for example: 0 0 , 1 2")

print("Choices: \n1.Quick Match (Versus BOT)\n2.Versus")
choice=int(input("Enter:"))   
print("\n")


def win():
    ok=False
    global player
    global bot
    bot=False
    player=False
    if (matrix[0][0]=="X" and matrix[0][1]=="X" and matrix[0][2]=="X") or \
       (matrix[1][0]=="X" and matrix[1][1]=="X" and matrix[1][2]=="X") or \
       (matrix[2][0]=="X" and matrix[2][1]=="X" and matrix[2][2]=="X") or \
       (matrix[0][0]=="X" and matrix[1][0]=="X" and matrix[2][0]=="X") or \
       (matrix[0][1]=="X" and matrix[1][1]=="X" and matrix[2][1]=="X") or \
       (matrix[0][2]=="X" and matrix[1][2]=="X" and matrix[2][2]=="X") or \
       (matrix[0][0]=="X" and matrix[1][1]=="X" and matrix[2][2]=="X") or \
       (matrix[0][2]=="X" and matrix[1][1]=="X" and matrix[2][0]=="X"):
                 ok=True
                 player=True
    if (matrix[0][0]=="O" and matrix[0][1]=="O" and matrix[0][2]=="O") or \
       (matrix[1][0]=="O" and matrix[1][1]=="O" and matrix[1][2]=="O") or \
       (matrix[2][0]=="O" and matrix[2][1]=="O" and matrix[2][2]=="O") or \
       (matrix[0][0]=="O" and matrix[1][0]=="O" and matrix[2][0]=="O") or \
       (matrix[0][1]=="O" and matrix[1][1]=="O" and matrix[2][1]=="O") or \
       (matrix[0][2]=="O" and matrix[1][2]=="O" and matrix[2][2]=="O") or \
       (matrix[0][0]=="O" and matrix[1][1]=="O" and matrix[2][2]=="O") or \
       (matrix[0][2]=="O" and matrix[1][1]=="O" and matrix[2][0]=="O"):
                 ok=True
                 bot=True
    return ok,bot,player

def filled():
    for i in range(len(matrix)):
         for j in range(len(matrix[i])):
             if matrix[i][j]==".": return False
    return True

def comp(difficulty=1):
    empty=[]
    for i in range(3):
        for j in range(3):
            if matrix[i][j]==".": empty.append((i,j))
    if not empty: return

    print("Computer move:")

    if difficulty==1: 
        x,y=random.choice(empty)
        matrix[x][y]="O"
        chosen.append([x,y])

    elif difficulty==2:  
        moved=False
        for i,j in empty:
            matrix[i][j]="O"
            if win()[1]:  
                chosen.append([i,j])
                moved=True
                break
            matrix[i][j]="."
        if not moved:
            for i,j in empty:
                matrix[i][j]="X"
                if win()[2]: 
                    matrix[i][j]="O"
                    chosen.append([i,j])
                    moved=True
                    break
                matrix[i][j]="."
        if not moved:
            x,y=random.choice(empty)
            matrix[x][y]="O"
            chosen.append([x,y])

    elif difficulty==3: 
        moved=False
       
        for i,j in empty:
            matrix[i][j]="O"
            if win()[1]:
                chosen.append([i,j])
                moved=True
                break
            matrix[i][j]="."
    
        if not moved:
            for i,j in empty:
                matrix[i][j]="X"
                if win()[2]:
                    matrix[i][j]="O"
                    chosen.append([i,j])
                    moved=True
                    break
                matrix[i][j]="."

        if not moved and matrix[1][1]==".":
            matrix[1][1]="O"
            chosen.append([1,1])
            moved=True
   
        if not moved:
            for i,j in [(0,0),(0,2),(2,0),(2,2)]:
                if matrix[i][j]==".":
                    matrix[i][j]="O"
                    chosen.append([i,j])
                    moved=True
                    break
 
        if not moved:
            x,y=random.choice(empty)
            matrix[x][y]="O"
            chosen.append([x,y])

    for row in matrix:
        print(row)
        print("\n")

def AI():
    global matrix, chosen
    matrix=[["."]*3 for _ in range(3)]
    chosen=[]

    if choice==1:
        print("Choose difficulty: \n1.Easy \n2.Medium \n3.Hard")
        difficulty=int(input("Enter:"))

        go=random.choice([1,2])
        if go==2:
            comp(difficulty)
        while True:
            if win()[0] or filled(): break
            while True:
                x,y=map(int,input("Your move: ").split())
                if matrix[x][y]==".":
                    matrix[x][y]="X"
                    chosen.append([x,y])
                    for row in matrix: print(row); print("\n")
                    break
                else:
                    print("INVALID MOVE")
            if win()[0] or filled(): break
            comp(difficulty)

        ok, bot_won, player_won=win()
        if ok and player_won:
            print("Player wins")
        elif ok and bot_won:
            print("Computer wins")
        elif filled():
            print("Tie")
    if choice==2:
        player1_name=input("Enter player 1 name:")
        player2_name=input("Enter player 2 name:")
        matrix=[["."]*3 for _ in range(3)]
        chosen=[]
    
        while True:
            if win()[0] or filled():
                break
            while True:
                x,y=map(int,input(player1_name).split())
                if matrix[x][y]==".":
                    matrix[x][y]="X"
                    chosen.append([x,y])
                    for row in matrix:
                        print(row)
                        print("\n")
                    break
                else:
                    print("INVALID MOVE")
    
            if win()[0] or filled():
                break
            while True:
                i,j=map(int,input(player2_name).split())
                if matrix[i][j]==".":
                    matrix[i][j]="O"
                    chosen.append([i,j])
                    for row in matrix:
                        print(row)
                        print("\n")
                    break
                else:
                    print("INVALID MOVE")
        ok, bot_won, player_won = win()
        if ok and player_won:
            print(player1_name,"wins ")
        elif ok and bot_won:
            print(player2_name,"wins ")
        else:
            print("Tie")
AI()

