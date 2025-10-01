import random

class BalloonGame:
    def __init__(self):
        self.bank = 0.0

    def play_round(self, round_num, balloons, reward, penalty=False):
        print(f"\n🎈 Round {round_num}: {balloons} balloons, {reward:.2f}$ per pump")
        for b in range(1, balloons + 1):
            pumps = 0
            explosion_point = random.randint(1, 20)  # random explosion
            balloon_money = 0.0
            while True:
                choice = input(f"Balloon {b}: [p]ump or [c]ash? (Bank=${self.bank:.2f}) ").strip().lower()
                if choice == "p":
                    pumps += 1
                    if pumps == explosion_point:
                        print("💥 Boom! Balloon exploded.")
                        if penalty:
                            loss = self.bank / 2
                            self.bank -= loss
                            print(f"⚠️ Penalty applied! Lost ${loss:.2f}. Bank now ${self.bank:.2f}")
                        balloon_money = 0
                        break
                    else:
                        balloon_money += reward
                        print(f"Pump successful! Current balloon = ${balloon_money:.2f}")
                elif choice == "c":
                    self.bank += balloon_money
                    print(f"✅ Cashed out ${balloon_money:.2f}. Bank = ${self.bank:.2f}")
                    break
                else:
                    print("Invalid choice. Press 'p' or 'c'.")

def main():
    game = BalloonGame()
    # Round 1
    game.play_round(round_num=1, balloons=30, reward=0.10, penalty=False)
    # Round 2
    game.play_round(round_num=2, balloons=20, reward=0.20, penalty=True)
    print(f"\n🏁 Game Over! Final Bank = ${game.bank:.2f}")

if __name__ == "__main__":
    main()
