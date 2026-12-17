# -*- coding: utf-8 -*-
"""
Created on Mon Apr  5 10:52:10 2021

@author: zhaoz
"""
from itertools import combinations
from collections import defaultdict

diseases = {"Alphaitis":
             {"A": "+", "B": "0", "C": "-", "D": "0", "E": "0", "F": "+", "G": "0", "H": "0", "I": "+",
              "J": "-", "K": "0", "L": "0", "M": "0", "N": "0", "O": "-", "P": "0", "Q": "0", "R": "0",
              "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "+"},
            "Betatosis":
             {"A": "0", "B": "0", "C": "-", "D": "0", "E": "+", "F": "-", "G": "0", "H": "0", "I": "+",
              "J": "+", "K": "0", "L": "0", "M": "0", "N": "0", "O": "0", "P": "0", "Q": "0", "R": "-",
              "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "-"},
            "Gammanoma":
             {"A": "0", "B": "+", "C": "+", "D": "+", "E": "+", "F": "+", "G": "0", "H": "0", "I": "0",
              "J": "0", "K": "0", "L": "0", "M": "0", "N": "0", "O": "0", "P": "0", "Q": "0", "R": "0",
              "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "+"},
            "Deltaccol":
             {"A": "0", "B": "0", "C": "+", "D": "0", "E": "0", "F": "0", "G": "0", "H": "-", "I": "0",
              "J": "0", "K": "0", "L": "0", "M": "0", "N": "0", "O": "0", "P": "0", "Q": "0", "R": "0",
              "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "-"},
            "Epsicusus":
             {"A": "0", "B": "0", "C": "+", "D": "0", "E": "0", "F": "0", "G": "0", "H": "0", "I": "+",
              "J": "+", "K": "0", "L": "0", "M": "0", "N": "0", "O": "0", "P": "0", "Q": "0", "R": "0",
              "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "+"}}
patient_1 = {'A': '0', 'B': '+', 'C': '+', 'D': '+', 'E': '-', 'F': '0', 'G': '+', 'H': '0', 'I': '0', 'J': '-', 'K': '-', 'L': '-', 'M': '0', 'N': '-', 'O': '0', 'P': '-', 'Q': '-', 'R': '0', 'S': '0', 'T': '0', 'U': '0', 'V': '0', 'W': '0', 'X': '-', 'Y': '0', 'Z': '0'}

patient_2 = {"A": "0", "B": "+", "C": "+", "D": "+", "E": "+", "F": "+", "G": "0", "H": "-", "I": "+", "J": "+", "K": "0", "L": "0", "M": "0", "N": "0", "O": "0", "P": "0", "Q": "0", "R": "0", "S": "0", "T": "0", "U": "0", "V": "0", "W": "0", "X": "0", "Y": "0", "Z": "+"}

# comb_names=["Alphaitis", "Betatosis", "Gammanoma"]

vitaminname=["A",]
names = list(diseases.keys())
vitamin={}
scorelist=[]
vitamindict={}
score=0
result=[]
finalresult=[]

for r in range(1,6):
    comb_names = list(combinations(names, r))
    # for i in range(len(comb_names)):
    #     name = comb_names[i]
    #     for j in range(26):
    #         vitamin[j] += diseases[name][j]
    # print(comb_names)
    for y in comb_names:
        scorelist=[]
        result=[]
        vitamin = defaultdict(list)
        for i in range(len(y)):
            name=y[i]
            for key, value in diseases[name].items():
                vitamin[key].append(value)
           
        vitamindict=dict(vitamin)        
        for key,value in vitamindict.items():
            score=0
            for j in range(len(value)):
                if value[j]=='+':
                    score+=1
                if value[j]=='0':
                    score+=0
                if value[j]=='-':
                    score+=-1
            scorelist.append(score)        
            # print(scorelist)
        for x in scorelist:
            if x>0:
                result.append('+')
            if x==0:
                result.append('0')
            if x<0:
                result.append('-')
        print(result)
        patient_1_vitamin=list(patient_1.values())
        
        if result==patient_1_vitamin:
            finalresult.append(list(y))
# if len(finalresult)>1:
#     print(finalresult)
# else:
#     finalresult1=finalresult[0]    
#     print(finalresult1)
# patient_1_vitamin=list(patient_1.values())

print(finalresult)
















