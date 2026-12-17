# -*- coding: utf-8 -*-
"""
Created on Wed Mar  3 11:34:56 2021

@author: zhaoz
"""

import nltk
# nltk.download('punkt')
# nltk.download('averaged_perceptron_tagger')

# sentence="I remember someone saying they could juggle but I can't remember who that was!"
path='D:\Python\SentenceReadingAgent\mostcommon.txt'
wordlist=open(path).read()


tokens=nltk.word_tokenize(wordlist)

tagged=nltk.pos_tag(tokens)

# print(tokens)
# print(tagged)

Name=[]
for i in range(20):
    Name.append(tagged[i][0])
# print(Name)

    
tagged_noName=tagged[21:]
# print(tagged_noName)

Nouns=[]                #NN,NNP,NNS
adjectives=[]           #JJ,JJR,JJS
verbs=[]                #VB,VBZ,VBP,VBN
adverbs=[]              #RB,RBR,RBS

RP=[]
DT=[]
IN=[]
TO=[]
CC=[]
PRP=[]                  #PRP,PRP$
CD=[]
EX=[]
LS=[]
MD=[]
PDT=[]
WDT=[]                  #WDT,WP,WRB

for j in tagged_noName:
    if j[1]=='NN' or j[1]=='NNP' or j[1]=='NNS':
        Nouns.append(j[0])
    if j[1]=='JJ' or j[1]=='JJR' or j[1]=='JJS':
        adjectives.append(j[0])
    if j[1]=='VB' or j[1]=='VBZ' or j[1]=='VBP' or j[1]=='VBN' or j[1]=='VBD':
        verbs.append(j[0])
    if j[1]=='RB' or j[1]=='RBR' or j[1]=='RBS':
        adverbs.append(j[0])
        
    if j[1]=='RP':
        RP.append(j[0])
    if j[1]=='DT':
        DT.append(j[0])    
    if j[1]=='IN':
        IN.append(j[0])    
    if j[1]=='TO':
        TO.append(j[0])
    if j[1]=='CC':
        CC.append(j[0])
    if j[1]=='PRP' or j[1]=='PRP$':
        PRP.append(j[0])    
    if j[1]=='CD':
        CD.append(j[0])    
    if j[1]=='EX':
        EX.append(j[0])    
    if j[1]=='LS':
        LS.append(j[0])    
    if j[1]=='MD':
        MD.append(j[0])
    if j[1]=='PDT':
        PDT.append(j[0])    
    if j[1]=='WDT' or j[1]=='WP' or j[1]=='WRB':
        WDT.append(j[0])
        
Total_num=len(Nouns)+len(adjectives)+len(verbs)+len(adverbs)+len(RP)+len(DT)+len(IN)+len(TO)+len(CC)+len(PRP)+len(CD)+len(EX)+len(LS)+len(MD)+len(PDT)+len(WDT)
# print(Total_num)
# print(len(Nouns),len(adjectives),len(verbs),len(adverbs),len(RP),len(DT),len(IN),len(TO),len(CC),len(PRP),len(CD),len(EX),len(LS),len(MD),len(PDT),len(WDT))

# print(WDT)
names=['Serena', 'Andrew', 'Bobbie', 'Cason', 'David', 'Farzana', 'Frank', 'Hannah', 'Ida', 'Irene', 'Jim', 'Jose', 'Keith', 'Laura', 'Lucy', 'Meredith', 'Nick', 'Ada', 'Yeeling', 'Yan']
nouns=['word', 'time', 'way', 'thing', 'day', 'sound', 'number', 'water', 'call', 'people', 'work', 'part', 'place', 'round', 'man', 'year', 'show', 'name', 'line', 'turn', 'cause', 'mean', 'move', 'sentence', 'air', 'end', 'home', 'hand', 'act', 'men', 'kind', 'need', 'house', 'picture', 'point', 'mother', 'world', 'self', 'earth', 'head', 'page', 'country', 'school', 'study', 'plant', 'cover', 'food', 'thought', 'eye', 'door', 'city', 'tree', 'cross', 'start', 'story', 'don抰', 'press', 'night', 'life', 'children', 'example', 'ease', 'paper', 'music', 'book', 'letter', 'river', 'car', 'feet', 'group', 'rain', 'room', 'friend', 'idea', 'fish', 'horse', 'cut', 'watch', 'color', 'face', 'wood', 'ready', 'list', 'talk', 'bird', 'body', 'family', 'pose', 'measure', 'state', 'product', 'class', 'wind', 'question', 'area', 'half', 'rock', 'order', 'fire', 'south', 'problem', 'piece', 'pass', 'farm', 'king', 'size', 'hour', 'step', 'ground', 'interest', 'travel', 'morning', 'vowel', 'war', 'lay', 'center', 'person', 'money', 'road', 'map', 'science', 'rule', 'cold', 'notice', 'voice', 'fall', 'power', 'town', 'fly', 'unit', 'machine', 'note', 'plan', 'star', 'box', 'field', 'rest', 'correct', 'pound', 'beauty', 'drive', 'teach', 'week', 'oh', 'quick', 'minute', 'mind', 'tail', 'produce', 'fact', 'street', 'lot', 'nothing', 'course', 'stay', 'force', 'surface', 'moon', 'island', 'foot', 'test', 'record', 'boat', 'gold', 'plane', 'age', 'wonder', 'thousand', 'game', 'shape', 'cool', 'heat', 'snow', 'language', 'animal', 'sea', 'mile', 'girl', 'dog', 'song', 'ship', 'table', 'sleep', 'inch', 'object', 'weight', 'mountain', 'bed', 'boy', 'father', 'side']
# verbs=['said', 'write', 'see', 'look', 'go', 'come', 'know', 'find', 'take', 'made', 'came', 'give', 'form', 'think', 'say', 'help', 'differ', 'tell', 'set', 'want', 'play', 'put', 'port', 'add', 'land', 'change', 'went', 'try', 'stand', 'found', , 'keep', 'saw', 'left', 'seem', 'begin', 'got', 'mark', 'care', 'carry', 'took', 'began', 'hear', 'plain', 'direct', 'leave', 'happen', 'told', 'hundred', 'am', 'love', 'serve', 'appear', 'figure', 'stood', 'gave', 'develop', 'ran', 'check', 'brought', 'fill', 'get', 'read', 'spell', 'let', 'grow', 'run', 'open', 'eat', 'heard', 'reach', 'listen', 'pull', 'cry', 'wait', 'decide', 'sit', 'make', 'follow', 'ask', 'build', 'answer', 'learn', 'draw', 'stop', 'feel', 'knew', 'remember', 'hold', 'lead', 'miss', 'bring', 'laugh', 'use', 'live']
adjectives=['hot', 'other', 'many', 'more', 'first', 'new', 'little', 'good', 'great', 'low', 'same', 'old', 'small', 'large', 'big', 'such', 'light', 'own', 'last', 'hard', 'late', 'real', 'few', 'next', 'white', 'walk', 'second', 'north', 'base', 'sure', 'main', 'usual', 'young', 'red', 'black', 'short', 'numeral', 'complete', 'top', 'whole', 'best', 'true', 'west', 'simple', 'several', 'pattern', 'slow', 'govern', 'fine', 'certain', 'dark', 'noun', 'able', 'contain', 'front', 'final', 'green', 'warm', 'free', 'strong', 'special', 'clear', 'full', 'blue', 'deep', 'busy', 'common', 'possible', 'dry', 'east', 'high', 'down', 'long']
conjunctions=['and', 'or', 'but', 'to', 'of', 'in', 'that', 'for', 'on', 'with', 'as', 'at', 'from', 'by', 'if', 'about', 'like', 'over', 'than', 'after', 'under', 'through', 'before', 'off', 'between', 'since', 'while', 'until', 'above', 'though', 'during', 'toward', 'against', 'behind', 'among']
places=['show', 'home', 'house', 'world', 'earth', 'country', 'school', 'city', 'tree', 'river', 'car', 'room', 'horse', 'wood', 'state', 'rock', 'south', 'farm', 'ground', 'center', 'road', 'town', 'star', 'street', 'course', 'surface', 'moon', 'island', 'boat', 'plane', 'game', 'sea', 'ship', 'table', 'mountain', 'bed']
numbers=['1','2','3','4','5','6','7','8','9']
verbs=['said', 'write', 'see', 'look', 'know', 'find', 'made', 'came', 'give', 'form', 'think', 'say', 'help', 'differ', 'tell', 'set', 'want', 'play', 'put', 'port', 'add', 'land', 'change', 'went', 'try', 'stand', 'found', 'keep', 'saw', 'left', 'seem', 'begin', 'mark', 'care', 'carry', 'took', 'began', 'hear', 'plain', 'direct', 'leave', 'happen', 'told', 'love', 'serve', 'appear', 'figure', 'stood', 'gave', 'develop', 'ran', 'check', 'brought', 'fill', 'read', 'spell', 'grow', 'run', 'open', 'eat', 'heard', 'reach', 'listen', 'pull', 'cry', 'wait', 'decide', 'sit', 'make', 'follow', 'ask', 'build', 'answer', 'learn', 'draw', 'stop', 'feel', 'knew', 'remember', 'hold', 'lead', 'miss', 'bring', 'laugh', 'use', 'live', 'walk',]
number_letters=['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'hundred']
how_str=['long', 'many', 'far', 'much']
personal=['it', 'you', 'he', 'I', 'his', 'they', 'we', 'your', 'she', 'their', 'them', 'her', 'him', 'my', 'me', 'our', 'us']
    
sentence="It is a small world after all."
sentence_str=sentence.rstrip('.').split()
question="How big is the world?"
question_str=question.rstrip('?').split()
# print(question_str)

if question_str[0]=='Who':
    for i in sentence_str:
        # print(i)
        if (i in names) and (i not in question_str):
            print(i)
if question_str[0]=='Where':
    for i in places:
        # print(i)
        if (i in sentence_str) and (i not in question_str):
            print(i)
        
if 'what time' in question or 'When' in question:
    for i in sentence_str:
        # print(i)
        if i[0] in numbers:
            print(i)

if (question_str[0]=='How') and ('How long' not in question) and ('How far' not in question) and ('How many' not in question) and ('How much' not in question):
    for i in verbs:
        if (i in sentence_str) and (i not in question_str):
            print(i)

if 'How far' in question:
    for i in range(len(sentence_str)):
        if (sentence_str[i] in number_letters) or (sentence_str[i] in numbers):
            print(sentence_str[i+1])

# if question_str[0]=='What':
#     for i in nouns:
#         # print(i)
#         if (i in sentence_str) and (i not in question_str):
#             print(i)

if 'How big' in question:
    for i in range(len(sentence_str)):
        if (sentence_str[i] in nouns) and (sentence_str[i] in question_str):
            if sentence_str[i-1] in adjectives:
                print(sentence_str[i-1])


                
if question_str[0]=='What' and question_str[-1]=='do':
    for i in range(len(sentence_str)):
        # print(i)
        if (sentence_str[i] in verbs) and (sentence_str[i] not in question_str):
                
            print(sentence_str[i])                
                
                
                
                
                
                
                
                
                
                
                
                
                