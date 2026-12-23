"""Search for keys using a cat as comparator."""

places = ["bag", "couch", "drawer", "pocket", "shoe"]
while len(places) > 1:
    print("Cat refuses to look in", places.pop(len(places) // 2))
print("Check the", places[0], "for the cat.")
