PromptProof — Version 1:--

A Python-Based Answer Evaluation Tool

📌 About the Project

PromptProof is a Python project designed to compare AI-generated answers against manually provided expected answers and calculate the test pass rate.

The project demonstrates how a simple Python program can evaluate answer consistency, identify mismatches, and generate a summary report.

🎯 Project Objective

The main objectives of PromptProof Version 1 are:

- Compare AI answers with expected answers.
- Identify matching and mismatching answers.
- Count the number of passed and failed test cases.
- Calculate the overall pass rate.
- Display a final test report.

⚙️ How It Works

1. Store test cases in a Python list.
2. Use dictionaries to organize each question, expected answer, and AI answer.
3. Iterate through the test cases using a "for" loop.
4. Compare the expected answer with the AI answer.
5. Mark the test as "PASS" if they match or "FAIL" if they do not.
6. Calculate and display the final pass rate.

🛠️ Technologies Used

- Programming Language: Python
- Environment: Python IDLE
- Concepts: Lists, dictionaries, loops, conditional statements, variables, counters, and arithmetic operations.

📊 Sample Output

For the five sample test cases:

- Total tests: 5
- Passed: 3
- Failed: 2
- Pass rate: 60%

⚠️ Current Limitations

This is the first prototype of PromptProof.

- Expected answers are entered manually.
- The program does not independently verify whether the expected answers are correct.
- AI answers are sample values entered into the code; the program is not yet connected to a live AI service.
- The pass rate measures matching results on the provided test cases, not the AI system's overall real-world accuracy.

🚀 Future Improvements — Version 2

The planned improvements include:

- Use official policies or trusted documents as the source of truth.
- Evaluate human answers and AI answers separately.
- Calculate human and AI pass rates.
- Calculate overall pass and fail rates.
- Generate a more detailed evaluation report.

📚 Learning Outcomes

Through this project, I practiced Python data structures, loops, conditional logic, counters, and basic evaluation metrics while exploring how software can help test AI-generated answers.

👩‍💻 Project Status

Version 1 — Basic prototype completed.

Version 2 is planned to introduce trusted reference answers and separate evaluation of human and AI responses.
