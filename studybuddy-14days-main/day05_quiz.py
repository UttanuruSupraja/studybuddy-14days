from studybuddy.chains import make_flashcards, make_quiz

topic = input("Enter your study topic: ")

print("\nGenerating flashcards...")
cards = make_flashcards(topic)

for i, card in enumerate(cards.flashcards, 1):
    print(f"\nFlashcard {i}")
    print("Question:", card.question)
    print("Answer:", card.answer)

print("\nGenerating quiz...")
quiz = make_quiz(topic)

score = 0

for i, question in enumerate(quiz.questions, 1):
    print(f"\nQuestion {i}: {question.question}")

    for j, option in enumerate(question.options):
        print(f"{j}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (0-3): "))
            if 0 <= answer <= 3:
                break
            print("Enter a number between 0 and 3.")
        except ValueError:
            print("Please enter a valid number.")

    if answer == question.correct_option_index:
        print("Correct!")
        score += 1
    else:
        correct = question.options[question.correct_option_index]
        print("Wrong! Correct answer:", correct)

print(f"\nYour final score: {score}/{len(quiz.questions)}")