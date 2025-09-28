import json
from typing import List, Dict


NUMBER_OF_LETTERS = 26

def read_sentence(filename: str) -> List[str]:
    with open(filename, "r") as file:
        data = json.load(file)

    return data


def find_category(sentence: str) -> str:
    all_letters = [x for x in sentence.lower() if x.isalpha()]
    all_unique_letters = set(all_letters)

    if len(all_unique_letters) == NUMBER_OF_LETTERS:
        if len(all_letters) > NUMBER_OF_LETTERS:
            category = "pangrams"
        else:
            category = "perfect pangrams"
    else:
        category = "non-pangrams"

    return category


def count_pangram(sentences: List[str]) -> Dict[str, int]:
    dict_count = {
        "non-pangrams": 0,
        "pangrams": 0,
        "perfect pangrams": 0,
    }
    for sentence in sentences:
        dict_count[find_category(sentence)] += 1

    return dict_count


def main():
    sentences = read_sentence("List of 1000 strings.json")
    dict_count = count_pangram(sentences)

    # Optional verification
    if len(sentences) != sum(dict_count.values()):
        print("The total of count doesn't match the number of sentenctes.")

    print(dict_count)


if __name__ == '__main__':
    main()