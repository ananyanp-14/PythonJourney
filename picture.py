picture=[
    [0,0,0,1,0,0,0],
    [0,0,1,1,1,0,0],
    [0,1,1,1,1,1,0],
    [1,1,1,1,1,1,1],
    [0,0,0,1,0,0,0],
    [0,0,0,1,0,0,0]    
]
for i in range(6):
    for j in range(7):
        if(picture[i][j]==0):
            print(" ",end='')
        if(picture[i][j]==1):
            print("*",end='')
    print("\n")

