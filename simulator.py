import numpy as np 
def calculate_scores(historical_scores,current_scores,remaining_matches,num_simulations,qualified_slots):
    if num_simulations<=0:
        raise ValueError("num simulation cannot lower than 1")
    if remaining_matches<0:
        raise ValueError("remaining_matches must be at least 0")
    if len(historical_scores)<qualified_slots or qualified_slots<1:
        raise ValueError("qualified_slots must be between 1 and the number of teams")
    if set(historical_scores.keys()) != set(current_scores.keys()):
        raise ValueError("the Key not equal")
    for team,scores in historical_scores.items():
        if len(scores)==0 and remaining_matches>0:
            raise ValueError(f"{team}= score not complete")
    qualified_count = {}
    qualified_100 = {}
    for team,score in historical_scores.items():
        ##qualified_count[team] = team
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
        

    for team,count in qualified_count.items():
    #qualified_count[team]+=1
        qualifiedper = (count/num_simulations)*100
        qualified_100[team]=qualifiedper
    
    return qualified_100,numbers