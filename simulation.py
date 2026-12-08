# %% Exercise 1 - one team simulation
import numpy as np
scores = [3,12,0,18,7,10]
current_score = 32
simulation = 1000
qualified = 0
sample = 3

score_new = np.array(scores)
rng = np.random.default_rng()
for i in range(simulation):
    simscore = rng.choice(score_new,sample)
    final = current_score+simscore.sum()
    if final>=60:
        qualified +=1
prob = (qualified/simulation)*100


# %% Exercise 2 - more than 1 team simulation

import numpy as np


historical_scores = {
    "MiTH": [15, 8, 3, 12, 7],
    "BRU": [3, 12, 0, 18, 10],
    "SP": [7, 20, 4, 8, 11]
}

current_scores = {
    "MiTH": 45,
    "BRU": 32,
    "SP": 38
}
remaining_matches = 3
qualified_slots = 2
num_simulations = 1000

def calculate_scores(historical_scores,current_scores,remaining_matches,num_simulations,qualified_slots):
    qualified_count = {}
    qualified_100 = {}
    for team,score in historical_scores.items():
        qualified_count[team] = team
        qualified_count[team] = 0
    numbers=[]
    rng = np.random.default_rng()
    for i in range(num_simulations):
        final_score = {}
    
        for team,scores in historical_scores.items():
            score = np.array(scores)
       
            sample= rng.choice(score,size=remaining_matches)
            total = current_scores[team]+sample.sum()
            final_score[team] = total
        ranking = sorted(final_score.items() ,key= lambda x:x[1] ,reverse=True)
        qualified = ranking[:qualified_slots]
        cutoff = qualified[-1][1]
        numbers.append(cutoff)

        for team,score in qualified:
            qualified_count[team]+=1
        

    for team,score in qualified_count.items():
    #qualified_count[team]+=1
        qualifiedper = (qualified_count[team]/num_simulations)*100
        qualified_100[team]=qualifiedper
    
    return qualified_100,numbers

result = calculate_scores(historical_scores,current_scores,remaining_matches,num_simulations,qualified_slots)


print(result)
list1000 = result[1]
prob = result[0]

#print(qualified_100)



#print(np.mean(numbers))
#print(np.median(numbers))
#print(np.min(numbers))
#print(np.max(numbers))
#print(np.percentile(numbers,10))
#print(np.percentile(numbers,50))
#print(np.percentile(numbers,90))

 

        

#print(numbers)



    




# %%
import numpy as np

players = {
    "KISS": [5, 3, 7],
    "Jacob": [2, 4, 1],
    "Baren": [3, 2, 4]
}

bonus = {
    "KISS": 10,
    "Jacob": 5,
    "Baren": 8
}
result ={}
for name,kills in players.items():

    final_kills = name[kills].sum()+bonus
    result[name] = final_kills

print(result)