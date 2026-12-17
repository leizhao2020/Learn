class SentenceReadingAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        pass

    def solve(self, sentence, question):
        #Add your code here! Your solve method should receive
		#two strings as input: sentence and question. It should
		#return a string representing the answer to the question.
        
        names=['Serena', 'Andrew', 'Bobbie', 'Cason', 'David', 'Farzana', 'Frank', 'Hannah', 'Ida', 'Irene', 'Jim', 'Jose', 'Keith', 'Laura', 'Lucy', 'Meredith', 'Nick', 'Ada', 'Yeeling', 'Yan', 'Red']
        nouns=['word', 'time', 'way', 'thing', 'day', 'sound', 'number', 'water', 'call', 'people', 'work', 'part', 'place', 'round', 'man', 'year', 'show', 'name', 'line', 'turn', 'cause', 'mean', 'move', 'sentence', 'air', 'end', 'home', 'hand', 'act', 'men', 'kind', 'need', 'house', 'picture', 'point', 'mother', 'world', 'self', 'earth', 'head', 'page', 'country', 'school', 'study', 'plant', 'cover', 'food', 'thought', 'eye', 'door', 'city', 'tree', 'cross', 'start', 'story', 'don抰', 'press', 'night', 'life', 'children', 'example', 'ease', 'paper', 'music', 'book', 'letter', 'river', 'car', 'feet', 'group', 'rain', 'room', 'friend', 'idea', 'fish', 'horse', 'cut', 'watch', 'color', 'face', 'wood', 'ready', 'list', 'talk', 'bird', 'body', 'family', 'pose', 'measure', 'state', 'product', 'class', 'wind', 'question', 'area', 'half', 'rock', 'order', 'fire', 'south', 'problem', 'piece', 'pass', 'farm', 'king', 'size', 'hour', 'step', 'ground', 'interest', 'travel', 'morning', 'vowel', 'war', 'lay', 'center', 'person', 'money', 'road', 'map', 'science', 'rule', 'cold', 'notice', 'voice', 'fall', 'power', 'town', 'fly', 'unit', 'machine', 'note', 'plan', 'star', 'box', 'field', 'rest', 'correct', 'pound', 'beauty', 'drive', 'teach', 'week', 'oh', 'quick', 'minute', 'mind', 'tail', 'produce', 'fact', 'street', 'lot', 'nothing', 'course', 'stay', 'force', 'surface', 'moon', 'island', 'foot', 'test', 'record', 'boat', 'gold', 'plane', 'age', 'wonder', 'thousand', 'game', 'shape', 'cool', 'heat', 'snow', 'language', 'animal', 'sea', 'mile', 'girl', 'dog', 'song', 'ship', 'table', 'sleep', 'inch', 'object', 'weight', 'mountain', 'bed', 'boy', 'father', 'side']
        adjectives=['hot', 'other', 'many', 'more', 'first', 'new', 'little', 'good', 'great', 'low', 'same', 'old', 'small', 'large', 'big', 'such', 'light', 'own', 'last', 'hard', 'late', 'real', 'few', 'next', 'white', 'walk', 'second', 'north', 'base', 'sure', 'main', 'usual', 'young', 'red', 'black', 'short', 'numeral', 'complete', 'top', 'whole', 'best', 'true', 'west', 'simple', 'several', 'pattern', 'slow', 'govern', 'fine', 'certain', 'dark', 'noun', 'able', 'contain', 'front', 'final', 'green', 'warm', 'free', 'strong', 'special', 'clear', 'full', 'blue', 'deep', 'busy', 'common', 'possible', 'dry', 'east', 'high', 'down', 'long']
        # conjunctions=['and', 'or', 'but', 'to', 'of', 'in', 'that', 'for', 'on', 'with', 'as', 'at', 'from', 'by', 'if', 'about', 'like', 'over', 'than', 'after', 'under', 'through', 'before', 'off', 'between', 'since', 'while', 'until', 'above', 'though', 'during', 'toward', 'against', 'behind', 'among']
        places=['show', 'home', 'house', 'world', 'earth', 'country', 'school', 'city', 'tree', 'river', 'car', 'room', 'horse', 'wood', 'state', 'rock', 'south', 'farm', 'ground', 'center', 'road', 'town', 'star', 'street', 'course', 'surface', 'moon', 'island', 'boat', 'plane', 'game', 'sea', 'ship', 'table', 'mountain', 'bed']
        numbers=['1','2','3','4','5','6','7','8','9']
        verbs=['said', 'write', 'see', 'look', 'know', 'find', 'made', 'came', 'give', 'form', 'think', 'say', 'help', 'differ', 'tell', 'set', 'want', 'play', 'put', 'port', 'add', 'land', 'change', 'went', 'try', 'stand', 'found', 'keep', 'saw', 'left', 'seem', 'begin', 'mark', 'care', 'carry', 'took', 'began', 'hear', 'plain', 'direct', 'leave', 'happen', 'told', 'love', 'serve', 'appear', 'figure', 'stood', 'gave', 'develop', 'ran', 'check', 'brought', 'fill', 'read', 'spell', 'grow', 'run', 'open', 'eat', 'heard', 'reach', 'listen', 'pull', 'cry', 'wait', 'decide', 'sit', 'make', 'follow', 'ask', 'build', 'answer', 'learn', 'draw', 'stop', 'feel', 'knew', 'remember', 'hold', 'lead', 'miss', 'bring', 'laugh', 'use', 'live', 'walk',]
        number_letters=['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'hundred']
        personal=['it', 'You', 'He', 'I', 'They', 'We', 'She', 'them','me', 'us', 'you', 'he', 'she', 'they']
        colors=['white', 'red', 'black', 'green', 'blue']
        times=['morning', 'afternoon', 'night', 'noon']
        
        
        
        sentence_str=sentence.rstrip('.').split()
        question_str=question.rstrip('?').split()
        
        
                
        if 'what time' in question or 'When' in question:
            for i in sentence_str:
                
                if i[0] in numbers:
                    return i
                if i in times:
                    return i
                
                
        if (question_str[0]=='How') and ('How long' not in question) and ('How far' not in question) and ('How many' not in question) and ('How much' not in question):
            for i in verbs:
                if (i in sentence_str) and (i not in question_str):
                    return i
        
        if 'How far' in question:
            for i in range(len(sentence_str)):
                if (sentence_str[i] in number_letters) or (sentence_str[i] in numbers):
                    return sentence_str[i+1]
        
        if 'How many' in question:
            for i in range(len(sentence_str)):
                if (sentence_str[i] in number_letters) or (sentence_str[i] in numbers):
                    return sentence_str[i+1] 
        
        
        if question_str[0]=='What' and question_str[-1]=='do':
            for i in range(len(sentence_str)):
                
                if (sentence_str[i] in verbs) and (sentence_str[i] not in question_str):
                    
                    return sentence_str[i]
        
        if 'How long' in question:
            for i in range(len(sentence_str)):
                if (sentence_str[i] in nouns) and (sentence_str[i] in question_str):
                    if sentence_str[i-1] in adjectives:
                        return sentence_str[i-1]        
                
        if 'How big' in question:
            for i in range(len(sentence_str)):
                if (sentence_str[i] in nouns) and (sentence_str[i] in question_str):
                    if sentence_str[i-1] in adjectives:
                        return sentence_str[i-1]        
                if sentence_str[i]=='very':
                    return sentence_str[i+1]
        if 'What color' in question:
            for i in colors:
                
                if (i in sentence_str) and (i not in question_str):
                    return i
        
        if question_str[0]=='What' and question_str[-1]=='name':
            for i in range(len(sentence_str)):
                
                if (sentence_str[i] in names) and (sentence_str[i] not in question_str):
                    
                    return sentence_str[i]
        
        if question_str[0]=='Who':
            for i in sentence_str:
                
                if (i in names) and (i not in question_str):
                    return i
                if (i in personal) and (i not in question_str):
                    return i
                
        if question_str[0]=='Where':
            for i in places:
                
                if (i in sentence_str) and (i not in question_str):
                    return i
        
        if question_str[0]=='What':
            for i in range(len(sentence_str)):
                
                if (sentence_str[i] in nouns) and (sentence_str[i] not in question_str):
                    if (sentence_str[i-1] in adjectives) and (sentence_str[i-1] in question_str):
                        return sentence_str[i]
                    else:    
                        return sentence_str[i]
        pass