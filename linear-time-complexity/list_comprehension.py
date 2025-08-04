fruits = [
    "apple", "banana", "orange", "grape", "kiwi", "mango", "pear", "peach", "plum", "cherry",
    "apple", "banana", "mango", "pineapple", "watermelon", "coconut", "pomegranate", "lime", "lemon", "tangerine",
    "fig", "guava", "papaya", "apricot", "blackberry", "blueberry", "raspberry", "cranberry", "dragonfruit", "passionfruit",
    "jackfruit", "lychee", "nectarine", "starfruit", "grapefruit", "persimmon", "currant", "date", "olive", "mulberry"
]

new_list = [x for x in fruits if x.startswith('a') or x.startswith('b') or x.startswith('c') or "a" in x or "b" in x or "c" in x or x.endswith('e') or x.endswith('f') or x.endswith('g') or x.endswith('t') ]
print(new_list)