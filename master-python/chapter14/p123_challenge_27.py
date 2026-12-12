def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags

print(add_tag("python"), add_tag("sql"))  # want 2 lists
