import random
import time
class Player:

    

    def __init__(self, name, balance):
        self.name = name
        self.pocket_balance = balance
        self.bank_balance = 0

    def walk(self):
        print(f"{self.name} is walking.")

    def deposit_to_bank(self, amount):
        if self.pocket_balance >= amount:
            self.pocket_balance -= amount
            self.bank_balance += amount
            print(f"{self.name} deposited ${amount} to bank. Pocket: ${self.pocket_balance}, Bank: ${self.bank_balance}")
        else:
            print(f"{self.name} does not have enough funds in pocket to deposit ${amount}.")

    def withdraw_from_bank(self, amount):
        if self.bank_balance >= amount:
            self.bank_balance -= amount
            self.pocket_balance += amount
            print(f"{self.name} withdrew ${amount} from bank. Pocket: ${self.pocket_balance}, Bank: ${self.bank_balance}")
        else:
            print(f"{self.name} does not have enough funds in bank to withdraw ${amount}.")

    def work(self):
        print(f"{self.name} is working.")
        earned = 0
        workChoice = input("Choose a work minigame to play (typing/math): ").lower()
        if workChoice == "typing":
            subjects = ["I", "You", "We", "They", "The worker"]
            verbs = ["finish", "start", "check", "write", "review"]
            objects = ["the task", "a report", "the job", "this file", "the work"]
            endings = ["quickly", "today", "on time", "with focus", "right now"]

            sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)} {random.choice(endings)}."
            print(f"Type the following sentence as fast as you can: '{sentence}'")
            input("Press Enter to start...")
            start_time = time.time()
            user_input = input()
            end_time = time.time()
            elapsed_time = end_time - start_time
            if user_input == sentence:
                earned =  max(3000, 10000 - int(elapsed_time * 10))  # Earn more for faster typing
                print(f"Great job! You completed the typing test in {elapsed_time:.2f} seconds and earned ${earned}.")
            else:
                print("Typing test failed. No earnings.")
        elif workChoice == "math":
            ops = ['+', '-', '*', '/']
            num1 = random.randint(1, 20)
            num2 = random.randint(1, 20)
            op = random.choice(ops)
            question = f"{num1} {op} {num2}"
            print(f"Solve the following math problem: {question}")
            input("Press Enter to start...")
            start_time = time.time()
            user_answer = input()
            end_time = time.time()
            elapsed_time = end_time - start_time
            correct_answer = eval(question)
            if user_answer and float(user_answer) == correct_answer:
                earned = max(3000, 10000 - int(elapsed_time * 10))  # Earn more for faster answers
                print(f"Correct! You solved the problem in {elapsed_time:.2f} seconds and earned ${earned}.")
            else:
                print(f"Incorrect. The correct answer was {correct_answer}. No earnings.")
        else:
            print("Invalid work minigame.")

        self.pocket_balance += earned
        print(f"{self.name} earned ${earned} from working.")
        print(f"Pocket: ${self.pocket_balance}, Bank: ${self.bank_balance}")

    def coinflips(self):
        print(f"{self.name} is playing Coin Flips.")
        coinBet = float(input("Enter your bet amount: "))
        if coinBet > self.pocket_balance:
            print("You do not have enough funds in pocket to place that bet.")
            return
        
        player_choice = input("Choose heads or tails: ").lower()
        result = random.choice(["heads", "tails"])
        print(f"The coin landed on: {result}")
        if player_choice == result:
            winnings = coinBet
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        else:
            self.pocket_balance -= coinBet
            print(f"{self.name} loses. You lose ${coinBet}.")
        print(f"Pocket: ${self.pocket_balance}, Bank: ${self.bank_balance}")

    def dice(self):
        print(f"{self.name} is playing Dice.")
        print(f"{self.name}, choose a number between 1 and 6: ")
        diceChoice = int(input("Enter your choice (1-6): "))
        diceBet = float(input("Enter your bet amount: "))
        if diceBet > self.pocket_balance:
            print("You do not have enough funds in pocket to place that bet.")
            return
        result = random.randint(1, 6)
        print(f"The dice rolled: {result}")
        if diceChoice == result:
            winnings = diceBet
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        else:
            self.pocket_balance -= diceBet
            print(f"{self.name} loses. You lose ${diceBet}.")
        print(f"Pocket: ${self.pocket_balance}, Bank: ${self.bank_balance}")

    def slots(self):
        print(f"{self.name} is playing Slots.")
        print ("pull the lever to play!")
        slotsBet = float(input("Enter your bet amount: "))
        if slotsBet > self.pocket_balance:
            print("You do not have enough funds in pocket to place that bet.")
            return
        print(f"{self.name} pulls the lever...")
        result = [random.choice(["🍒", "🍋", "🔔", "7️⃣", "💎", "🍀"]) for _ in range(3)]
        print(f"Result: {' '.join(result)}")
        if result[0] == result[1] == result[2]:
            winnings = slotsBet * 18
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        elif result[0] == result[1] or result[1] == result[2] or result[0] == result[2]:
            winnings = slotsBet * 2
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        else:
            self.pocket_balance -= slotsBet
            print(f"{self.name} loses. You lose ${slotsBet}.")

    def roulette(self):
        print(f"{self.name} is playing Roulette.")
        rouletteChoice = int(input("Choose a number to bet on (0-36): "))
        rouletteColorChoice = input("Choose a color to bet on (red/black): ").lower()
        rouletteBet = float(input("Enter your bet amount: "))
        if rouletteBet > self.pocket_balance:
            print("You do not have enough funds in pocket to place that bet.")
            return
        result_number = random.randint(0, 36)
        result_color = "red" if result_number % 2 == 0 else "black"
        print(f"The roulette landed on: {result_number} ({result_color})")
        if rouletteChoice == result_number and rouletteColorChoice == result_color:
            winnings = rouletteBet * 36
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        elif rouletteChoice == result_number or rouletteColorChoice == result_color:
            winnings = rouletteBet * 2
            self.pocket_balance += winnings
            print(f"{self.name} wins! You gain ${winnings}.")
        else:
            self.pocket_balance -= rouletteBet
            print(f"{self.name} loses. You lose ${rouletteBet}.")

    def gamble(self):
        choice = int(input("Choose a game to play: 1. Coin Flips, 2. Dice, 3. Slots, 4. Roulette: "))
        if choice == 1:
            self.coinflips()
        elif choice == 2:
            self.dice()
        elif choice == 3:
            self.slots()
        elif choice == 4:
            print("Roulette coming soon!")
        else:
            print("Invalid choice.")

class Game:

    def __init__(self):
        pass

    def start(self):
        print("Welcome to the game!")
        player_name = input("Enter your name: ")
        player = Player(player_name, 10000)
        print(f"Hello, {player.name}! Your pocket balance is ${player.pocket_balance}, bank balance is ${player.bank_balance}.")

        while True:
            action = input("What would you like to do? (walk, work, deposit, withdraw, gamble, quit): ").lower()
            if action == "walk":
                player.walk()

            elif action == "work":
                player.work()

            elif action == "deposit":
                amount = float(input("Enter amount to deposit to bank: "))
                player.deposit_to_bank(amount)

            elif action == "withdraw":
                amount = float(input("Enter amount to withdraw from bank: "))
                player.withdraw_from_bank(amount)

            elif action == "gamble":
                player.gamble()

            elif action == "quit":
                print("Thanks for playing!")
                break
            else:
                print("Invalid action. Please try again.")

if __name__ == "__main__":
    Game = Game()
    Game.start()

         
        