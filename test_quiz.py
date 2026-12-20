import unittest

from quiz import QUESTIONS, ask_answer, run_quiz


class QuizTests(unittest.TestCase):
    def test_questions_cover_requested_topics_and_have_explanations(self):
        question_text = " ".join(question.prompt.lower() for question in QUESTIONS)
        for topic in ("password manager", "multi-factor", "updates", "backup", "message"):
            with self.subTest(topic=topic):
                self.assertIn(topic, question_text)
        self.assertEqual(len(QUESTIONS), 5)
        for question in QUESTIONS:
            with self.subTest(question=question.prompt):
                self.assertGreaterEqual(len(question.choices), 2)
                self.assertGreaterEqual(question.answer, 1)
                self.assertLessEqual(question.answer, len(question.choices))
                self.assertTrue(question.explanation)

    def test_invalid_answers_are_retried_until_in_range(self):
        responses = iter(("not a number", "", "0", "5", "2"))
        messages = []
        answer = ask_answer(
            QUESTIONS[0],
            lambda _prompt: next(responses),
            messages.append,
        )
        self.assertEqual(answer, 2)
        self.assertEqual(sum("Please enter a number" in message for message in messages), 4)

    def test_quiz_scores_answers_and_shows_explanations(self):
        responses = iter(("bad", "0", *(str(question.answer) for question in QUESTIONS)))
        output = []
        score = run_quiz(lambda _prompt: next(responses), output.append)
        self.assertEqual(score, len(QUESTIONS))
        self.assertTrue(any("Your score: 5/5" in line for line in output))
        self.assertEqual(sum(line.startswith("Explanation:") for line in output), 5)
        self.assertTrue(any("Please enter a number" in line for line in output))

    def test_wrong_answers_reduce_final_score(self):
        responses = iter(
            str(question.answer % len(question.choices) + 1) for question in QUESTIONS
        )
        output = []
        score = run_quiz(lambda _prompt: next(responses), output.append)
        self.assertEqual(score, 0)
        self.assertTrue(any("Your score: 0/5" in line for line in output))
        self.assertTrue(any("The best answer is 1:" in line for line in output))


if __name__ == "__main__":
    unittest.main()
