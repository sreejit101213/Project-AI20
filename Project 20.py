import requests
import random
import html

CATEGORIES_URL = "https://opentdb.com/api_category.php"
BASE_API_URL = "https://opentdb.com/api.php?amount=10&type=multiple"

def get_categories():
    try:
        response = requests.get(CATEGORIES_URL)
        if response.status_code == 200:
            data = response.json()
            return data.get('trivia_categories', [])
    except Exception:
        pass
    return []

def get_quiz_questions(category_id):
    url = f"{BASE_API_URL}&category={category_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data.get('response_code') == 0 and data.get('results'):
                return data['results']
    except Exception:
        pass
    return None

def choose_category(categories):
    print("Available Quiz Categories:\n")
    for idx, cat in enumerate(categories, 1):
        print(f"{idx:2d}. {cat['name']}")
    
    while True:
        try:
            choice = int(input(f"\nSelect a category number (1-{len(categories)}): "))
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
        except ValueError:
            pass
        print(f"Invalid input! Please enter a number between 1 and {len(categories)}.")

def run_quiz():
    print("Welcome to the Ultimate Trivia Quiz!\n")
    
    categories = get_categories()
    if not categories:
        print("Failed to load categories. Exiting...")
        return
    
    selected_category = choose_category(categories)
    print(f"\nLoading your {selected_category['name']} quiz...\n")
    
    questions = get_quiz_questions(selected_category['id'])
    if not questions:
        print("Failed to fetch questions for this category!")
        return

    score = 0

    for i, q in enumerate(questions, 1):
        question = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        incorrect = [html.unescape(a) for a in q['incorrect_answers']]

        options = incorrect + [correct]
        random.shuffle(options)

        print(f"Question {i}: {question}")
        for idx, option in enumerate(options, 1):
            print(f"  {idx}. {option}")

        while True:
            try:
                choice = int(input("\nEnter your answer (1-4): "))
                if 1 <= choice <= len(options):
                    break
            except ValueError:
                pass
            print("Invalid Input! Please enter 1-4")

        if options[choice-1] == correct:
            print("✅ Correct\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct Answer: {correct}\n")

    print("--- Final Results ---")
    print(f"Final Score: {score} / {len(questions)}")
    print(f"Percentage: {(score / len(questions)) * 100:.1f}%\n")

if __name__ == "__main__":
    while True:
        run_quiz()
        
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye.")
            break
        print("\n" + "="*40 + "\n")