"""An offline quiz about everyday security habits."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Question:
    prompt: str
    choices: tuple[str, ...]
    answer: int
    explanation: str


QUESTIONS = (
    Question(
        "What is a useful reason to use a password manager?",
        (
            "It can create and store a different strong password for each account.",
            "It makes every account use the same password.",
            "It sends your passwords to people who ask for them.",
            "It removes the need to protect your devices.",
        ),
        1,
        "Unique passwords limit the damage if one account is compromised. Protect "
        "the password manager itself with a strong master password and MFA when available.",
    ),
    Question(
        "What does multi-factor authentication (MFA) add to a sign-in?",
        (
            "A second kind of proof, such as an authenticator prompt or security key.",
            "A requirement to reuse your password on another site.",
            "A guarantee that an account can never be compromised.",
            "A request to share your password with support.",
        ),
        1,
        "MFA adds another verification factor, making a stolen password less useful. "
        "It reduces risk but cannot guarantee an account is safe.",
    ),
    Question(
        "Why should you install updates from your device or software's normal updater?",
        (
            "Updates can fix security weaknesses as well as bugs.",
            "Updates make it safe to open every attachment.",
            "Updates replace the need for backups.",
            "Updates ensure your passwords never need changing.",
        ),
        1,
        "Security updates often fix known weaknesses. Use the built-in updater or "
        "the software provider's normal update process.",
    ),
    Question(
        "Which backup habit is most helpful if a device fails or files are damaged?",
        (
            "Keep a separate backup and occasionally check that files can be restored.",
            "Keep the only copy of files on the device.",
            "Assume synced files can always be recovered.",
            "Wait until something goes wrong before making a backup.",
        ),
        1,
        "A separate backup can help recover from device loss or file damage. Test "
        "restoring it so you know the backup works.",
    ),
    Question(
        "A message creates urgency and asks you to open an unexpected attachment. What should you do?",
        (
            "Pause, verify the request through a separate trusted channel, and avoid the attachment meanwhile.",
            "Open it quickly because urgent messages are usually genuine.",
            "Reply with your password to confirm your identity.",
            "Forward it to everyone so they can decide.",
        ),
        1,
        "Unexpected urgency and attachments can be warning signs. Verify using a "
        "known contact method rather than relying on the message itself.",
    ),
)


def ask_answer(question: Question, input_fn, output_fn) -> int:
    """Return a valid 1-based answer, retrying malformed or out-of-range input."""
    for index, choice in enumerate(question.choices, start=1):
        output_fn(f"  {index}. {choice}")

    while True:
        response = input_fn(f"Your answer (1-{len(question.choices)}): ").strip()
        try:
            answer = int(response)
        except ValueError:
            answer = 0
        if 1 <= answer <= len(question.choices):
            return answer
        output_fn(f"Please enter a number from 1 to {len(question.choices)}.")


def run_quiz(input_fn=None, output_fn=print) -> int:
    """Run the quiz and return the number of correct answers."""
    if input_fn is None:
        input_fn = input

    output_fn("Security Awareness Quiz")
    output_fn("Choose the best answer for each question. No personal information is needed.")
    score = 0

    for number, question in enumerate(QUESTIONS, start=1):
        output_fn(f"\n{number}. {question.prompt}")
        answer = ask_answer(question, input_fn, output_fn)
        if answer == question.answer:
            score += 1
            output_fn("Correct!")
        else:
            correct_choice = question.choices[question.answer - 1]
            output_fn(f"Not quite. The best answer is {question.answer}: {correct_choice}")
        output_fn(f"Explanation: {question.explanation}")

    output_fn(f"\nYour score: {score}/{len(QUESTIONS)}")
    return score


if __name__ == "__main__":
    run_quiz()
