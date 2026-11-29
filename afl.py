import random

print('AFL Match Predictor')

team1 = input("Enter the name of the first team: ")
team2 = input("Enter the name of the second team: ")

team1_goals = random.randint(5, 20)
team2_goals = random.randint(5, 20)
team1_behinds = random.randint(3, 15)
team2_behinds = random.randint(3, 15)

team1_score = team1_goals * 6 + team1_behinds
team2_score = team2_goals * 6 + team2_behinds

print('FINAL SCORE')
print(f'{team1}: {team1_goals}. {team1_behinds} ({team1_score})')
print(f'{team2}: {team2_goals}. {team2_behinds} ({team2_score})')

margin = abs(team1_score - team2_score)

if team1_score > team2_score:
    print(f'{team1} wins by {margin} points!')
elif team2_score > team1_score:
    print(f'{team2} wins by {margin} points!') 
else:
    print("It's a draw!")
