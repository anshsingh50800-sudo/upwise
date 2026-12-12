def add_item(item, basket=[]):        # shared list!
    basket.append(item)
    return basket

print(add_item("pen"), add_item("ink"))

def add_item_fixed(item, basket=None):
    basket = [] if basket is None else basket
    basket.append(item)
    return basket

print(add_item_fixed("pen"), add_item_fixed("ink"))
