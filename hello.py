def greet(name="world"):
    return f"Hello, {name}!"


if __name__ == "__main__":
    assert greet() == "Hello, world!"
    assert greet("GitHub") == "Hello, GitHub!"
    print(greet())
