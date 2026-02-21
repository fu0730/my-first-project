import random

results = [
    ("大吉", "最高の運勢！何をやってもうまくいく日です！"),
    ("中吉", "なかなか良い運勢！前向きに行動しよう！"),
    ("小吉", "ちょっといいことがありそう！"),
    ("吉",   "穏やかな一日になりそうです。"),
    ("末吉", "じわじわ運気が上がってくるかも？"),
    ("凶",   "今日はおとなしくしていよう…明日に期待！"),
]

print("🎋 おみくじを引きます...")
print()

result, message = random.choice(results)

print(f"  結果: 【{result}】")
print(f"  {message}")
print()
print("今日も良い一日を！")
