from itertools import combinations
from collections import defaultdict

class MonsterDiagnosisAgent:
    def __init__(self):
        # If you want to do any initial processing, add it here.
        pass

    def solve(self, diseases, patient):
        # Add your code here!
        #
        # The first parameter to this method is a list of diseases, represented as a
        # list of 2-tuples. The first item in each 2-tuple is the name of a disease. The
        # second item in each 2-tuple is a dictionary of symptoms of that disease, where
        # the keys are letters representing vitamin names ("A" through "Z") and the values
        # are "+" (for elevated), "-" (for reduced), or "0" (for normal).
        #
        # The second parameter to this method is a particular patient's symptoms, again
        # represented as a dictionary where the keys are letters and the values are
        # "+", "-", or "0".
        #
        # This method should return a list of names of diseases that together explain the
        # observed symptoms. If multiple lists of diseases can explain the symptoms, you
        # should return the smallest list. If multiple smallest lists are possible, you
        # may return any sufficiently explanatory list.
       
        # raise Exception(f"Diseases:\n{diseases}\n patient:\n{patient}")        
        
        names = list(diseases.keys())
        vitamin={}
        scorelist=[]
        vitamindict={}
        score=0
        result=[]
        finalresult=[]
        
        for r in range(1,len(names)+1):
            comb_names = list(combinations(names, r))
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
                            score-=1
                    scorelist.append(score)        
            
                for x in scorelist:
                    if x>0:
                        result.append('+')
                    if x==0:
                        result.append('0')
                    if x<0:
                        result.append('-')
                        
                patient_vitamin=list(patient.values())
        
                if result==patient_vitamin:
                    return list(y)
                else:
                    continue
        
        
        # if len(finalresult)>1:
            # return finalresult[0]
        # if len(finalresult)==0:
        #     return ['']
        # else:
               
        #     return finalresult[0]
        
        
        pass

