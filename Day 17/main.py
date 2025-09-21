from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank=[]

for ques in question_data:
    question_text= ques["question"]
    question_answer= ques["correct_answer"]
    new_question= Question(question_text,question_answer)
    question_bank.append(new_question)


quiz= QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_question()

print("You've completed the quiz :D")
print(f"Your final score: {quiz.score}/{quiz.question_number}")