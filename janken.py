import random

# じゃんけんの手を表すリスト
hands = ["グー", "チョキ", "パー"]

# 勝敗判定を行う関数
# user_choice: ユーザーの手（0 = グー, 1 = チョキ, 2 = パー）
# cpu_choice: CPUの手
# 戻り値: "win" / "lose" / "draw"
def judge(user_choice, cpu_choice):
    if user_choice == cpu_choice:
        return "draw"

    # グー(0)はチョキ(1)に勝つ、チョキ(1)はパー(2)に勝つ、パー(2)はグー(0)に勝つ
    if (user_choice == 0 and cpu_choice == 1) or \
       (user_choice == 1 and cpu_choice == 2) or \
       (user_choice == 2 and cpu_choice == 0):
        return "win"

    return "lose"

# 初心者向けのコメントを表示する関数
def beginner_comment(result):
    if result == "win":
        print("いいですね！勝ちパターンを覚えて、次も自信を持って選びましょう。\n")
    elif result == "lose":
        print("残念でした。次は相手の手を予想してみると良いですよ。\n")
    else:
        print("引き分けでも勝負は続きます。次の一手を大切に。\n")

# メインのゲーム処理
def main():
    target_wins = 4
    print(f"=== {target_wins}勝先取のじゃんけんゲーム ===")
    print("グー: 0, チョキ: 1, パー: 2")
    print("まずはプレイヤー名を入力してください。")

    player_name = input("プレイヤー名: ").strip()
    if not player_name:
        player_name = "あなた"

    print(f"\nこんにちは、{player_name}さん。{target_wins}勝したほうが勝ちです。")
    print("0, 1, 2 のいずれかを入力してください。初心者でも大丈夫です！\n")

    user_wins = 0
    cpu_wins = 0
    user_streak = 0
    cpu_streak = 0
    user_bonus = 0
    cpu_bonus = 0
    user_behind = False
    cpu_behind = False
    round_number = 0

    while user_wins < target_wins and cpu_wins < target_wins:
        round_number += 1

        while True:
            try:
                user_input = input(f"第{round_number}回戦 - {player_name}の手: ")
                user_choice = int(user_input)
                if user_choice not in [0, 1, 2]:
                    raise ValueError
                break
            except ValueError:
                print("0, 1, 2 のいずれかの数字を入力してください。")

        cpu_choice = random.randint(0, 2)
        result = judge(user_choice, cpu_choice)

        print(f"{player_name}: {hands[user_choice]} | CPU: {hands[cpu_choice]}")

        if result == "win":
            user_wins += 1
            user_streak += 1
            cpu_streak = 0
            print("あなたの勝ちです！")
            if user_streak == 2:
                user_bonus += 1
                print(f"連勝ボーナス！{player_name}の連勝 {user_streak} 回で +1 ボーナス点")
            elif user_streak == 3:
                user_bonus += 2
                print(f"3連勝ボーナス！{player_name}の連勝 {user_streak} 回で +2 ボーナス点")
        elif result == "lose":
            cpu_wins += 1
            cpu_streak += 1
            user_streak = 0
            print("CPUの勝ちです。")
            if cpu_streak == 2:
                cpu_bonus += 1
                print(f"連勝ボーナス！CPUの連勝 {cpu_streak} 回で +1 ボーナス点")
            elif cpu_streak == 3:
                cpu_bonus += 2
                print(f"3連勝ボーナス！CPUの連勝 {cpu_streak} 回で +2 ボーナス点")
        else:
            print("引き分けです。")
            user_streak = 0
            cpu_streak = 0

        user_total = user_wins + user_bonus
        cpu_total = cpu_wins + cpu_bonus
        if user_total < cpu_total:
            user_behind = True
        elif cpu_total < user_total:
            cpu_behind = True

        beginner_comment(result)
        print(f"現在のスコア - {player_name}: {user_wins} 勝 + {user_bonus} ボーナス, CPU: {cpu_wins} 勝 + {cpu_bonus} ボーナス\n")

    print("=== 結果発表 ===")
    print(f"{player_name}の勝ち数: {user_wins} (ボーナス: {user_bonus})")
    print(f"CPUの勝ち数: {cpu_wins} (ボーナス: {cpu_bonus})")

    if user_wins + user_bonus > cpu_wins + cpu_bonus:
        if user_behind:
            print(f"大逆転！{player_name}さん、最後にひっくり返しての勝利です！")
        else:
            print(f"おめでとうございます、{player_name}さん！合計ポイントであなたの勝ちです！")
    elif user_wins + user_bonus < cpu_wins + cpu_bonus:
        if cpu_behind:
            print("CPUが大逆転で勝利しました。次回は負けませんね！")
        else:
            print("残念！ CPUの合計ポイントが上回りました。次回もがんばりましょう！")
    else:
        print("引き分けです。ボーナス差で勝負が決まりましたね！")

if __name__ == "__main__":
    main()
