def format_name(f_name, l_name):
    """takes in f_name and l_name and coverts them so that only the
    first letter is capitalized"""
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


formatted_name = format_name("AnGeLa", "YU")

length = len(formatted_name)



