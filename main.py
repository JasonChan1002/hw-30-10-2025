list = [] 

with open("scores.txt", "r") as file:
    for line in file:
        parts = line.strip().split(",")
        if len(parts) == 3:
            player = parts[0].strip()
            game = parts[1].strip()
            score = int(parts[2].strip())
            list.append({"player": player, "game": game, "score": score})

print("scores:")
for item in list:
    print(item["player"], "-", item["game"], "- score:", item["score"])

userin = input("enter the name of the game u wanna view: ").strip()
filter = []

for x in list:
    if x["game"].lower() == userin.lower():
        filter.append(x)

if not filter:
    print("\nno records found for", userin)
else:
    print("\nplayers who play", userin, ":")
    for x in filter:
        print(x["player"], "score:", x["score"])

    highest = filter[0]
    for x in filter:
        if x["score"] > highest["score"]:
            highest = x

    print("highest score for", userin, ":", str(highest["score"]), "by", highest["player"])

print("\nThanks for checking the leaderboard!")
