# people_calculator_user_input.py

def main():
    people = []

    print("Welcome to the People Calculator!")
    n = int(input("Enter number of people: "))

    # User enters data
    for i in range(n):
        name = input(f"Enter name of person {i+1}: ")
        age = int(input(f"Enter age of {name}: "))
        people.append({"name": name, "age": age})

    # Automatic calculation
    total_age = sum(person['age'] for person in people)
    average_age = total_age / n
    oldest_person = max(people, key=lambda x: x['age'])
    youngest_person = min(people, key=lambda x: x['age'])

    # Automatic output
    print("\n--- People Summary ---")
    print(f"Total people: {n}")
    print(f"Total age: {total_age}")
    print(f"Average age: {average_age:.2f}")
    print(f"Oldest person: {oldest_person['name']} ({oldest_person['age']} years)")
    print(f"Youngest person: {youngest_person['name']} ({youngest_person['age']} years)")

if __name__ == "__main__":
    main()
