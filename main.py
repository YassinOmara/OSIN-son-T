from modules.username_variations import generate_variations


def main():

    print("=========sigma===========")
    print("       OSIN(son)T")
    print("=========sigma===========")

    username = input("\nEnter username: ")

    results = generate_variations(username)

    print("\nPossible variations:\n")

    for index, variation in enumerate(results, start=1):
        print(f"{index}. {variation}")

    print("\nSearch preparation complete.")


if __name__ == "__main__":
    main()
