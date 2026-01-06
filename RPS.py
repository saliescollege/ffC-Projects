import random

def player(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    else:
        opponent_history.clear()

    n = 3
    play_order = {}

    if len(opponent_history) < n:
        return random.choice(['R', 'P', 'S'])

    last_three = "".join(opponent_history[-n:])
    
    for i in range(len(opponent_history) - n):
        pattern = "".join(opponent_history[i:i + n])
        next_move = opponent_history[i + n]
        
        if pattern not in play_order:
            play_order[pattern] = {'R': 0, 'P': 0, 'S': 0}
        
        play_order[pattern][next_move] += 1

    if last_three in play_order:
        prediction = max(play_order[last_three], key=play_order[last_three].get)
    else:
        prediction = random.choice(['R', 'P', 'S'])

    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    return ideal_response[prediction]