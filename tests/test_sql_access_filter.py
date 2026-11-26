
from backend.app.services.sql_retrieval import build_matter_filter
from backend.app.services.user_loader import get_user

usernames = [
    "gc.sharma",
    "adv.rao",
    "adv.khan",
    "comp.deshpande",
    "comp.bose"
]

for username in usernames:
    user = get_user(username)

    condition, parameters = build_matter_filter(user)

    print(f"\nUser: {username}")
    print("Condition:", condition or "No matter restriction")
    print("Parameters:", parameters)
