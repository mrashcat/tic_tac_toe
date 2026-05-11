#!/usr/bin/env python3

import sys

def win_checker(game):
    O_win = False
    X_win = False

    # search for wins in rows
    for row in game:
        if row.count("X") == 3:
            X_win = True
            if X_win:
                return X_win
        elif row.count("O") == 3:
            O_win = True
            if O_win:
                return O_win

    # search for wins in columns
    col_check = []
    for i in range(len(game[0])):
        col = ""
        for j in range(len(game)):
            col += game[j][i]
        col_check.append(col)

    for c in col_check:
        if c.count("X") == 3:
            X_win = True
            if X_win:
                return X_win
        if c.count("O") == 3:
            O_win = True    
            if O_win:
                return O_win                                                                                                                                 
                                                                                                                                                             
    # search for wins diagonally                                                                                                                             
    left_diag = ""                                                                                                                                           
    for n in range(3):                                                                                                                                       
        left_diag += game[n][n]                                                                                                                              
                                                                                                                                                             
    right_diag = ""                                                                                                                                          
    for n in range(3):                                                                                                                                       
        right_diag += game[2 - n][n]                                                                                                                         
                                                                                                                                                             
    if left_diag.count("X") == 3:                                                                                                                            
            X_win = True
            if X_win:
                return X_win                                                                                                                                    
                                                                                                                                                             
    elif left_diag.count("O") == 3:                                                                                                                          
        O_win = True
        if O_win:
            return O_win                                                                                                                                         
                                                                                                                                                             
    if right_diag.count("X") == 3:                                                                                                                           
        X_win = True
        if X_win:
            return X_win                                                                                                                                         
                                                                                                                                                             
    elif right_diag.count("O") == 3: 
        O_win = True
        if O_win:
                return O_win
    return False


grid = [["#", "#", "#"],
        ["#", "#", "#"],
        ["#", "#", "#"]]

game_on = True
d = {"l":0, "m":1, "r":2}

# eg_input = r3
while game_on:
    o_player = input()
    (pos, row) = list(o_player)
    grid[int(row) - 1][d[pos]] = "O"

    O_win = win_checker(grid)
    
    #########################
    new_grid = []
    for line in grid:
        new_l = ""
        for i in range(len(line)):
            if i != len(line) - 1:
                new_l += line[i] + "|"
            else:
                new_l += line[i]
        new_grid.append(new_l)

    count = 0
    for l in new_grid:
        print(l)
        count += 1
        if count < 3:
            print("-----")
    if O_win:
        print("O wins!!")
        break
    #########################

    x_player = input()
    (pos, row) = list(x_player)
    grid[int(row) - 1][d[pos]] = "X"
    X_win = win_checker(grid)

    new_grid = []
    for line in grid:
        new_l = ""
        for i in range(len(line)):
            if i != len(line) - 1:
                new_l += line[i] + "|"
            else:
                new_l += line[i]
        new_grid.append(new_l)

    count = 0
    for l in new_grid:
        print(l)
        count += 1
        if count < 3:
            print("-----")
    if X_win:
        print("X wins!!")
        break
    #########################
    