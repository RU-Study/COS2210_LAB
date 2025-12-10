


print("--- Multiple Choice Answer Checker ---")

while True:
	correct_answers = input("Enter the string of correct answers (type 'exit' to quit): ").upper()

	if correct_answers == 'EXIT':
		print("Exiting program. Goodbye!")
		break

	student_answers = input("Enter the string of student's answers: ").upper()
	correct_count = 0

	if len(student_answers) != len(correct_answers):
		print("Incomplete answer")
		print("-------------------------------------")
		continue

	for index, answer in enumerate(correct_answers):
		if answer == student_answers[index]:
			correct_count += 1

	print(f"Number of correct answers: {correct_count}")
	print("-------------------------------------")