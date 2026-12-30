full_dot = "●"
empty_dot = "○"


def create_character(name, strength, intelligence, charisma):
    # Name validation
    if not isinstance(name, str):
        return "The character name should be a string"
    if not name:
        return "The character should have a name"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"

    # Stats validation
    # Integer validation
    if (
        not isinstance(strength, int)
        or not isinstance(intelligence, int)
        or not isinstance(charisma, int)
    ):
        return "All stats should be integers"

    # More than 1 validation
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    # Less than 4 validation
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"
    # Stats sum validation
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Information output (ugly variant)
    # return f"{name}\nSTR {full_dot * strength}{empty_dot * (10 - strength)}\nINT {full_dot * intelligence}{empty_dot * (10 - intelligence)}\nCHA {full_dot * charisma}{empty_dot * (10 - charisma)}"

    return (
        name,
        f"STR {full_dot * strength}{empty_dot * (10 - strength)}",
        f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}",
        f"CHA {full_dot * charisma}{empty_dot * (10 - charisma)}",
    )


print(create_character("ren", strength=4, intelligence=2, charisma=1))
