def generate_variations(username):

    username = username.strip()

    variations = set()

    #og username
    variations.add(username)

    #in lowercase
    variations.add(username.lower())

    #remove spaces
    variations.add(username.replace(" ", ""))

    #different connectors
    variations.add(username.replace(" ", "_"))
    variations.add(username.replace(" ", "-"))
    variations.add(username.replace(" ", "."))

    #Add the
    variations.add("the" + username.replace(" ", ""))
    variations.add("the_" + username.replace(" ", "_"))

    #remove duplicates and empty entries
    variations = {
        name for name in variations if name
    }

    return sorted(variations)


if __name__ == "__main__":

    username = input("Enter username: ")

    results = generate_variations(username)

    print("\nGenerated variations:")

    for result in results:
        print(result)
