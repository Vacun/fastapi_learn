def get_name_with_age(name: str,age: int):
    name_with_age = name + " is this old " + str(age)
    return name_with_age


def main():
    print(get_name_with_age('jon dow',2))


if __name__ == "__main__":
    main()
