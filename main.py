  # Student Email and Identifier Validation
# Python Activity-Based Learning Project

def validate_email(email):
    errors = []

    # Check for empty email
    if email == "":
        errors.append("Email address is missing.")
        return errors

    # Check number of @ symbols
    at_count = email.count("@")

    if at_count == 0:
        errors.append("Missing '@' symbol.")
        return errors
    elif at_count > 1:
        errors.append("Email contains more than one '@' symbol.")
        return errors

    # Split email into username and domain
    username, domain = email.split("@")

    if username == "":
        errors.append("Username is missing.")

    if domain == "":
        errors.append("Domain name is missing.")
        return errors

    # Check username characters
    allowed_username = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-"

    for char in username:
        if char not in allowed_username:
            errors.append("Username contains an invalid character.")
            break

    # Check malformed separators in username
    if username.startswith(".") or username.endswith("."):
        errors.append("Username cannot start or end with a dot.")

    if ".." in username:
        errors.append("Username cannot contain consecutive dots.")

    # Check domain format
    if "." not in domain:
        errors.append("Domain extension is missing.")
    else:
        domain_parts = domain.split(".")

        if domain_parts[0] == "":
            errors.append("Domain name is missing before the dot.")

        if domain_parts[-1] == "":
            errors.append("Domain extension is missing after the dot.")

        if len(domain_parts[-1]) < 2:
            errors.append("Domain extension must contain at least 2 characters.")

        # Check domain characters and separators
        allowed_domain = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-."

        for char in domain:
            if char not in allowed_domain:
                errors.append("Domain contains an invalid character.")
                break

        if ".." in domain:
            errors.append("Domain cannot contain consecutive dots.")

        for part in domain_parts:
            if part.startswith("-") or part.endswith("-"):
                errors.append("Domain sections cannot start or end with a hyphen.")
                break

            if part == "":
                continue

    return errors


def validate_registration_id(reg_id):
    errors = []

    # Example registration ID format: 23CS001
    # Rules: 2 digits + 2 uppercase letters + 3 digits

    if reg_id == "":
        errors.append("Registration ID is missing.")
        return errors

    if len(reg_id) != 7:
        errors.append("Registration ID must contain exactly 7 characters.")
