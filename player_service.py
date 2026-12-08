def predict_kills(kills,remaining_matches):
    
    average = sum(kills)/len(kills)
    predict = average*remaining_matches
    return average,predict