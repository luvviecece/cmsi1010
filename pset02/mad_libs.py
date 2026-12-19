import random


TEMPLATES = [
    {
        "text": "The :adjective ghost is behind you!",
        "author": "Professor Toal",
    },
    {
        "text": (
            "Some :adjective :creature with a :weapon is eating :dessert."
        ),
        "author": "Professor Toal",
    },
    {
        "text": "Look! A :adjective :noun will :verb :adverb in the :place.",
        "author": "whole class",
    },
    {
        "text": "The :adjective :animal :verb over the :adjective :object.",
        "author": "Professor Toal",
    },
    {
        "text": "The :adjective ghost opened the door and shouted :exclamation!",
        "author": "Professor Toal",
    },
    {
        "text": "The :color pumpkin :action through the :adjective house.",
        "author": "Chelsea Rob",
    },
    {
        "text": "The :color :animal :action down the :adjective street.",
        "author": "Chelsea Rob",
    },
    {
        "text": "Five :adjective children :action on Halloween night.",
        "author": "Chelsea Rob",
    },
    {
        "text": "The :color haunted house was actually a :adjective :object.",
        "author": "Chelsea Rob",
    },
    {
        "text": ":color bats flew into the :adjective :object.",
        "author": "Chelsea Rob",
    },
    {
        "text": "Learning Python can be quite :adjective.",
        "author": "Chelsea Rob",
    },
]

YES_ANSWERS = {
    "yes",
    "y",
    "yeah",
    "yep",
    "sí",
    "si",
    "oui",
    "yuh",
    "ya",
    "yea",
    "ye",
    "yup",
}


def _article_for(word):
    """Return 'an' if word starts with a vowel sound, else 'a'."""
    cleaned = word.strip().lower()
    if cleaned and cleaned[0] in "aeiou":
        return "an"
    return "a"


def complete_story(story):
    """Fill each placeholder while keeping the punctuation after it."""
    tokens = story.split()
    completed_words = []
    for index, word in enumerate(tokens):
        if word.startswith(":"):
            placeholder = word.rstrip(".,!?;:")
            description = placeholder[1:]
            while True:
                answer = input(
                    f"Enter a word for {description}: "
                ).strip()
                if 1 <= len(answer) <= 30:
                    break
                print("Please enter between 1 and 30 characters.")
            if index > 0 and completed_words[-1].lower() in ("a", "an"):
                article = _article_for(answer)
                if completed_words[-1][0].isupper():
                    article = article.capitalize()
                completed_words[-1] = article
            word = word.replace(placeholder, answer, 1)
        completed_words.append(word)
    return " ".join(completed_words)


def main():
    while True:
        template = random.choice(TEMPLATES)
        completed_story = complete_story(template["text"])
        print()
        print(completed_story)
        print(f"Story by: {template['author']}")
        print()

        response = input(
            "Would you like to play again? Enter yes, no, or exit: "
        ).strip().lower()
        if response not in YES_ANSWERS:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
