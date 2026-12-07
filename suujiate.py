import random
a=random.randint(1,100)
print("数字を当ててください。")
c=0
while True:
    b=int(input("1から100までの数字を入力してください: "))
    c=c+1
    if b<a:
        print("もっと大きい数字です。")
    elif b>a:
        print("もっと小さい数字です。")
    else:
        print("正解です！")
        break
print(f"あなたは{c}回で正解しました。")
