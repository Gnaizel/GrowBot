
def main():
    repo = UserRepository()
    service = UserService(repo)

    user = service.create_user("Alice", "alice@example.com")
    print("Created:", user)

    found = service.get_user_by_id(user.id)
    print("Found:", found)

if __name__ == "__main__":
    main()