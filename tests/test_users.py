from backend.app.services.user_loader import load_users, get_user

users = load_users()

print("Total demo users:", len(users))

user = get_user("adv.rao")

print("\n--- USER DETAILS ---")
print("Username:", user["username"])
print("Role:", user["role"])
print("Matters:", user["matters"])