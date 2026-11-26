def can_access_document(user: dict, document: dict) -> bool:

    # Check role-based access
    if user["role"] not in document["access_roles"]:
        return False

    # General documents do not have matter restrictions
    if document["matter_id"] == "NONE":
        return True

    # General Counsel has access to all matters
    if "*" in user["matters"]:
        return True

    # Check matter-based access
    if document["matter_id"] not in user["matters"]:
        return False

    return True