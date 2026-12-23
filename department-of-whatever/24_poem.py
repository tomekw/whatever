"""Write a haiku with a strict word budget."""

words = "the server is down the server is still down please stop asking the server is down again".split()
for n in (5, 7, 5):
    print(*words[:n])
    words = words[n:]
