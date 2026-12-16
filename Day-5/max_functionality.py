student_scores = [150, 142, 185, 120, 171, 184, 24, 31, 45, 50]

# what is the total exam score 
max_score = 0
for score in student_scores:
    if score > max_score: 
        max_score = score
print(max_score)

""" The loop goes through each of these numbers, the first score is euqal to 150, is 150 greater than 0 yes, then we 
carry out max_score = score so the current max score becomes 150, we then move onto the next score which is 142. is 142 greater than 150 no, so it is not assigned to max_score . each time we 
loop through is the score greater than the previosu mazimum. Finally we exit the indention so that we are outisde and print the max score.  """