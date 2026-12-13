import pandas as pd
import statistics

# Define the Likert scale
likert_scale = {
    "Strongly disagree": 1,
    "Disagree": 2,
    "Neutral": 3,
    "Agree": 4,
    "Strongly agree": 5
}

# Students' responses
responses = [
    "Agree",
    "Strongly agree",
    "Neutral",
    "Agree",
    "Disagree"
]

scores = []

for r in responses:
    score = likert_scale[r]
    scores.append(score)
    
print("These are the scores: ", scores)
print("The most common answer is: ", statistics.mode(scores))

# convert responses into numerical values
# scores = [likert_scale[r] for r in responses] # this is called list comprehension, it is the for loop but in 1 line

# print(scores)