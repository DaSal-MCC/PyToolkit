#The main game module. After inputting all the data in the main cli, the game is played here.

import random
import time
from collections import Counter
from io import StringIO

def play(w1: list, w2: list, w3: list, w4: list, lv: int, en: list, boss: list) -> str:
        """The main game, featuring turn-based combat and custom characters. Regardless of the 
        outcome, the result will always be a string stating to play again on a different terminal."""
        
        if w1 == None:
                w1 = ["[Nobody/Downed]"]
        if w2 == None:
                w2 = ["[Nobody/Downed]"]
        if w3 == None:
                w3 = ["[Nobody/Downed]"]
        if w4 == None:
                w4 = ["[Nobody/Downed]"]

        enemyAmt = 0
        heroTurn = True
        
        print()
        print("Your party enters a dungeon...")
        time.sleep(2)
        i = 1
        while (i < lv):
                enemyAmt = random.randint(1, 3)
                enemyList = []
                enemyCount = []
                
                e = 0
                while (e < enemyAmt):
                        enemyList.append(en.copy())
                        enemyCount.append(en[0])
                        e = e + 1

                print(f"Level {i}")
                print()
                time.sleep(1)
                print("Enemies have appeared!")

                # e = 1
                # while (e <= len(enemyList)):
                #         print(f"{e}. {enemyList[e - 1][0]} - {enemyList[e - 1][1]} HP")
                #         e = e + 1
                # print()
                print(enCountOrganize(Counter(enemyCount)))

                heroTurn = True

                while (len(enemyList) != 0):
                        while heroTurn == True:
                                print("Choose a warrior to act:")
                                print(f"1. {w1[0]}")
                                print(f"2. {w2[0]}")
                                print(f"3. {w3[0]}")
                                print(f"4. {w4[0]}")

                                heroChoice = input()
                                t = True
                                while t == True:     
                                        try:
                                                heroChoice = int(heroChoice)

                                                t = False
                                        except:
                                                print("Please enter a number.")
                                                heroChoice = input()        

                                if heroChoice == 1:
                                        if w1[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w1[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")

                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()

                                                if answer == 1:
                                                        print("Pick a target:")

                                                        e = 1
                                                        while (e <= len(enemyList)):
                                                                print(f"{e}. {enemyList[e - 1][0]} - {enemyList[e - 1][1]} HP")
                                                                e = e + 1

                                                        answer = input()
                                                        t = True
                                                        while t == True:     
                                                                try:
                                                                        answer = int(answer)
                                                                        print(f"Targeting {enemyList[answer - 1][0]}")
                                                                        t = False
                                                                except:
                                                                        print("An error occurred. Recheck the number entered and try again.")
                                                                        answer = input()

                                                        print()
                                                        print(f"{w1[0]} attacked {enemyList[answer - 1][0]}")
                                                        enemyList[answer - 1][1] = enemyList[answer - 1][1] - w1[2]
                                                        print(f"{w1[2]} damage dealt!")

                                                        if enemyList[answer - 1][1] <= 0:
                                                                print(f"{enemyList[answer - 1][0]} defeated!")
                                                                print()
                                                                enemyList.pop(answer - 1)
                                                                if len(enemyList) == 0:
                                                                        print(f"LEVEL {i} CLEARED!")
                                                                        print("Congrats, heroes! Now, onwards!")
                                                                        print()
                                                                        i = i + 1
                                                        heroTurn = False

                                                elif answer == 2:
                                                        if w1[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w1[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")

                                                                answer = input()

                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("Invalid number, try again")
                                                                        

                                                                if answer == w1:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w1[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w1[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()

                                if heroChoice == 2:
                                        if w2[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w2[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")

                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()

                                                if answer == 1:
                                                        print("Pick a target:")

                                                        e = 1
                                                        while (e <= len(enemyList)):
                                                                print(f"{e}. {enemyList[e - 1][0]} - {enemyList[e - 1][1]} HP")
                                                                e = e + 1

                                                        answer = input()
                                                        t = True
                                                        while t == True:     
                                                                try:
                                                                        answer = int(answer)
                                                                        print(f"Targeting {enemyList[answer - 1][0]}")
                                                                        t = False
                                                                except:
                                                                        print("An error occurred. Recheck the number entered and try again.")
                                                                        answer = input()

                                                        
                                                        print(f"{w2[0]} attacked {enemyList[answer - 1][0]}")
                                                        enemyList[answer - 1][1] = enemyList[answer - 1][1] - w2[2]
                                                        print(f"{w2[2]} damage dealt!")

                                                        if enemyList[answer - 1][1] <= 0:
                                                                print(f"{enemyList[answer - 1][0]} defeated!")
                                                                print()
                                                                enemyList.pop(answer - 1)
                                                                if len(enemyList) == 0:
                                                                        print(f"LEVEL {i} CLEARED!")
                                                                        print("Congrats, heroes! Now, onwards!")
                                                                        print()
                                                                        i = i + 1
                                                        heroTurn = False

                                                elif answer == 2:
                                                        if w2[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w2[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")

                                                                answer = input()

                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")

                                                                if answer == w2:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w2[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w2[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()

                                if heroChoice == 3:
                                        if w3[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w3[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")

                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()

                                                if answer == 1:
                                                        print("Pick a target:")

                                                        e = 1
                                                        while (e <= len(enemyList)):
                                                                print(f"{e}. {enemyList[e - 1][0]} - {enemyList[e - 1][1]} HP")
                                                                e = e + 1

                                                        answer = input()
                                                        t = True
                                                        while t == True:     
                                                                try:
                                                                        answer = int(answer)
                                                                        print(f"Targeting {enemyList[answer - 1][0]}")
                                                                        t = False
                                                                except:
                                                                        print("An error occurred. Recheck the number entered and try again.")
                                                                        answer = input()

                                                        
                                                        print(f"{w3[0]} attacked {enemyList[answer - 1][0]}")
                                                        enemyList[answer - 1][1] = enemyList[answer - 1][1] - w3[2]
                                                        print(f"{w3[2]} damage dealt!")

                                                        if enemyList[answer - 1][1] <= 0:
                                                                print(f"{enemyList[answer - 1][0]} defeated!")
                                                                print()
                                                                enemyList.pop(answer - 1)
                                                                if len(enemyList) == 0:
                                                                        print(f"LEVEL {i} CLEARED!")
                                                                        print("Congrats, heroes! Now, onwards!")
                                                                        print()
                                                                        i = i + 1
                                                        heroTurn = False

                                                elif answer == 2:
                                                        if w3[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w3[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")

                                                                answer = input()

                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")

                                                                if answer == w3:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w3[0]} healed themselves for 50 HP!")     
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w3[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()

                                if heroChoice == 4:
                                        if w4[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w4[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")

                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()

                                                if answer == 1:
                                                        print("Pick a target:")

                                                        e = 1
                                                        while (e <= len(enemyList)):
                                                                print(f"{e}. {enemyList[e - 1][0]} - {enemyList[e - 1][1]} HP")
                                                                e = e + 1

                                                        answer = input()
                                                        t = True
                                                        while t == True:     
                                                                try:
                                                                        answer = int(answer)
                                                                        print(f"Targeting {enemyList[answer - 1][0]}")
                                                                        t = False
                                                                except:
                                                                        print("An error occurred. Recheck the number entered and try again.")
                                                                        answer = input()

                                                        
                                                        print(f"{w4[0]} attacked {enemyList[answer - 1][0]}")
                                                        enemyList[answer - 1][1] = enemyList[answer - 1][1] - w4[2]
                                                        print(f"{w4[2]} damage dealt!")

                                                        if enemyList[answer - 1][1] <= 0:
                                                                print(f"{enemyList[answer - 1][0]} defeated!")
                                                                print()
                                                                enemyList.pop(answer - 1)
                                                                if len(enemyList) == 0:
                                                                        print(f"LEVEL {i} CLEARED!")
                                                                        print("Congrats, heroes! Now, onwards!")
                                                                        print()
                                                                        i = i + 1
                                                        heroTurn = False

                                                elif answer == 2:
                                                        if w4[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w4[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")

                                                                answer = input()

                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                                                                                
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")

                                                                if answer == w4:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w4[0]} healed themselves for 50 HP!")        
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w4[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()

                        if (len(enemyList) != 0):
                                print("Enemy team's turn!")

                        e = 1
                        while (e <= len(enemyList)):
                                print(f"{e}. {enemyList[e - 1][0]} is attacking...")
                                time.sleep(3)
                                target = random.randint(1, 4)

                                if target == 1:
                                        target = w1
                                if target == 2:
                                        target = w2
                                if target == 3:
                                        target = w3
                                if target == 4:
                                        target = w4

                                if target[0] == "[Nobody/Downed]":
                                        print(f"{enemyList[e - 1][0]} flinched and couldn't attack!")
                                else:
                                        print(f"{enemyList[e - 1][0]} used {enemyList[e - 1][2]} on {target[0]}!")
                                        target[1] = target[1] - enemyList[e - 1][3]
                                        print(f"{enemyList[e - 1][3]} damage dealt!")
                                
                                        if target[1] <= 0:
                                                print(f"{target[0]} was SLAIN! They are now out of your party!")
                                                target[0] = "[Nobody/Downed]"

                                                if w1[0] == "[Nobody/Downed]" and w2[0] == "[Nobody/Downed]" and w3[0] == "[Nobody/Downed]" and w4[0] == "[Nobody/Downed]":
                                                        print("Your entire party is dead! End of the road...")
                                                        print()
                                                        time.sleep(5)
                                                        print("GAME OVER")
                                                        print(f"Reached level {i} out of {lv}")
                                                        time.sleep(1)
                                                        print()
                                                        print("Start a new terminal to play again!")
                                                        return
                                                        
                                e = e + 1
                        print()
                        heroTurn = True
        if i == lv:
                print(f"Level {i}")
                print()
                print("This is it. The boss's lair...")
                time.sleep(3)
                print(f"{boss[0]} HAS APPEARED!")
                print()
                heroTurn = True
                while (boss[1] > 0):
                        print(f"Current boss health: {boss[1]} HP")
                        print()
                        while heroTurn == True:
                                print("Choose a warrior to act:")
                                print(f"1. {w1[0]}")
                                print(f"2. {w2[0]}")
                                print(f"3. {w3[0]}")
                                print(f"4. {w4[0]}")
                        
                                heroChoice = input()
                                t = True
                                while t == True:     
                                        try:
                                                heroChoice = int(heroChoice)
                        
                                                t = False
                                        except:
                                                print("Please enter a number.")
                                                heroChoice = input()        
                        
                                if heroChoice == 1:
                                        if w1[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w1[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")
                        
                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()
                        
                                                if answer == 1:
                                                        print()
                                                        print(f"{w1[0]} attacked {boss[0]}")
                                                        boss[1] = boss[1] - w1[2]
                                                        print(f"{w1[2]} damage dealt!")
                        
                                                        if boss[1] <= 0:
                                                                print(f"BOSS DEFEATED!")
                                                                print("You did it! Congratulations!")
                                                                print()
                                                                time.sleep(3)
                                                                print(f"Reached level {i} out of {lv}")
                                                                print("Cleared dungeon!")

                                                                stream = StringIO("Remaining warriors: ")
                                                                stream.seek(0, 2)

                                                                heroList = [w1, w2, w3, w4]
                                                                h = 0
                                                                while h < len(heroList):
                                                                        if heroList[h][0] != "[Nobody/Downed]":
                                                                                stream.write(f"<{heroList[h][0]}, {heroList[h][1]} HP> ")
                                                                        h = h + 1
                                                                stream.seek(0)
                                                                print(stream.readlines())
                                                                stream.close()

                                                                time.sleep(1)
                                                                print()
                                                                print("Start a new terminal to play again!")
                                                                return
                                                        heroTurn = False
                        
                                                elif answer == 2:
                                                        if w1[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w1[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")
                        
                                                                answer = input()
                        
                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("Invalid number, try again")
                        
                        
                                                                if answer == w1:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w1[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w1[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()
                        
                                if heroChoice == 2:
                                        if w2[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w2[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")
                        
                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()
                        
                                                if answer == 1:
                                                        print(f"{w2[0]} attacked {boss[0]}")
                                                        boss[1] = boss[1] - w2[2]
                                                        print(f"{w2[2]} damage dealt!")
                        
                                                        if boss[1] <= 0:
                                                                print(f"BOSS DEFEATED!")
                                                                print("You did it! Congratulations!")
                                                                print()
                                                                time.sleep(3)
                                                                print(f"Reached level {i} out of {lv}")
                                                                print("Cleared dungeon!")

                                                                stream = StringIO("Remaining warriors: ")
                                                                stream.seek(0, 2)
                                                                
                                                                heroList = [w1, w2, w3, w4]
                                                                h = 0
                                                                while h < len(heroList):
                                                                        if heroList[h][0] != "[Nobody/Downed]":
                                                                                stream.write(f"<{heroList[h][0]}, {heroList[h][1]} HP> ")
                                                                        h = h + 1
                                                                stream.seek(0)
                                                                print(stream.readlines())
                                                                stream.close()

                                                                time.sleep(1)
                                                                print()
                                                                print("Start a new terminal to play again!")
                                                                return
                                                        heroTurn = False
                        
                                                elif answer == 2:
                                                        if w2[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w2[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")
                        
                                                                answer = input()
                        
                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")
                        
                                                                if answer == w2:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w2[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w2[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()
                        
                                if heroChoice == 3:
                                        if w3[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w3[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")
                        
                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()
                        
                                                if answer == 1:
                                                        print(f"{w3[0]} attacked {boss[0]}")
                                                        boss[1] = boss[1] - w3[2]
                                                        print(f"{w3[2]} damage dealt!")
                        
                                                        if boss[1] <= 0:
                                                                print(f"BOSS DEFEATED!")
                                                                print("You did it! Congratulations!")
                                                                print()
                                                                time.sleep(3)
                                                                print(f"Reached level {i} out of {lv}")
                                                                print("Cleared dungeon!")

                                                                stream = StringIO("Remaining warriors: ")
                                                                stream.seek(0, 2)
                                                                
                                                                heroList = [w1, w2, w3, w4]
                                                                h = 0
                                                                while h < len(heroList):
                                                                        if heroList[h][0] != "[Nobody/Downed]":
                                                                                stream.write(f"<{heroList[h][0]}, {heroList[h][1]} HP> ")
                                                                        h = h + 1
                                                                stream.seek(0)
                                                                print(stream.readlines())
                                                                stream.close()

                                                                time.sleep(1)
                                                                print()
                                                                print("Start a new terminal to play again!")
                                                                return
                                                        heroTurn = False
                        
                                                elif answer == 2:
                                                        if w3[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w3[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")
                        
                                                                answer = input()
                        
                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")
                        
                                                                if answer == w3:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w3[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w3[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()
                        
                                if heroChoice == 4:
                                        if w4[0] == "[Nobody/Downed]":
                                                print("There's no one in this slot; pick someone else")
                                        else:
                                                print(f"What will {w4[0]} do?")
                                                print(f"1. Attack")
                                                print(f"2. Support")
                        
                                                answer = input()
                                                t = True
                                                while t == True:     
                                                        try:
                                                                answer = int(answer)
                                                                t = False
                                                        except:
                                                                print("Please enter a number.")
                                                                answer = input()
                        
                                                if answer == 1:
                                                        print(f"{w4[0]} attacked {boss[0]}")
                                                        boss[1] = boss[1] - w4[2]
                                                        print(f"{w4[2]} damage dealt!")
                        
                                                        if boss[1] <= 0:
                                                                print(f"BOSS DEFEATED!")
                                                                print("You did it! Congratulations!")
                                                                print()
                                                                time.sleep(3)
                                                                print(f"Reached level {i} out of {lv}")
                                                                print("Cleared dungeon!")

                                                                stream = StringIO("Remaining warriors: ")
                                                                stream.seek(0, 2)
                                                                
                                                                heroList = [w1, w2, w3, w4]
                                                                h = 0
                                                                while h < len(heroList):
                                                                        if heroList[h][0] != "[Nobody/Downed]":
                                                                                stream.write(f"<{heroList[h][0]}, {heroList[h][1]} HP> ")
                                                                        h = h + 1
                                                                stream.seek(0)
                                                                print(stream.readlines())
                                                                stream.close()

                                                                time.sleep(1)
                                                                print()
                                                                print("Start a new terminal to play again!")
                                                                return
                                                        heroTurn = False
                        
                                                elif answer == 2:
                                                        if w4[3] == "None":
                                                                print("This warrior has no support ability!")
                                                        elif w4[3] == "Heal":
                                                                print("Who should this warrior heal?")
                                                                if w1[0] != "[Nobody/Downed]":
                                                                        print(f"1. {w1[0]}")
                                                                if w2[0] != "[Nobody/Downed]":
                                                                        print(f"2. {w2[0]}")
                                                                if w3[0] != "[Nobody/Downed]":
                                                                        print(f"3. {w3[0]}")
                                                                if w4[0] != "[Nobody/Downed]":
                                                                        print(f"4. {w4[0]}")
                        
                                                                answer = input()
                        
                                                                if int(answer) == 1:
                                                                        if w1[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w1
                                                                elif int(answer) == 2:
                                                                        if w2[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w2
                                                                elif int(answer) == 3:
                                                                        if w3[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w3
                                                                elif int(answer) == 4:
                                                                        if w4[0] == "[Nobody/Downed]":
                                                                                print("There's no one in this slot; pick someone else")
                        
                                                                        else:
                                                                                answer = w4
                                                                else:
                                                                        print("There's no one in this slot; pick someone else")
                        
                                                                if answer == w4:
                                                                        answer[1] = answer[1] + 50
                                                                        print(f"{w4[0]} healed themselves for 50 HP!")
                                                                        heroTurn = False
                                                                else:
                                                                        try:
                                                                                answer[1] = answer[1] + 50
                                                                                print(f"{w4[0]} healed {answer[0]} for 50 HP!")
                                                                                heroTurn = False
                                                                        except:
                                                                                print()
                        
                        print(f"{boss[0]}'s turn...")
                        time.sleep(3)
                        bossAtk = random.randint(1, 2)

                        if bossAtk == 1:
                                target = random.randint(1, 4)
                                
                                if target == 1:
                                        target = w1
                                if target == 2:
                                        target = w2
                                if target == 3:
                                        target = w3
                                if target == 4:
                                        target = w4

                                if target[0] == "[Nobody/Downed]":
                                        print(f"{boss[0]} flinched and couldn't do anything!")
                                else:
                                        print(f"{boss[0]} used {boss[2]} on {target[0]}!")
                                        target[1] = target[1] - boss[3]
                                        print(f"{boss[3]} damage dealt!")
                                        if target[1] <= 0:
                                                print(f"{target[0]} was SLAIN! They are now out of your party!")
                                                target[0] = "[Nobody/Downed]"
                                        
                                                if w1[0] == "[Nobody/Downed]" and w2[0] == "[Nobody/Downed]" and w3[0] == "[Nobody/Downed]" and w4[0] == "[Nobody/Downed]":
                                                        print("Your entire party is dead! End of the road...")
                                                        print()
                                                        time.sleep(5)
                                                        print("GAME OVER")
                                                        print(f"Reached level {i} out of {lv}")
                                                        time.sleep(1)
                                                        print()
                                                        print("Start a new terminal to play again!")
                                                        return
                        else:
                                print(f"{boss[0]} used {boss[4]} on itself!")
                                boss[1] = boss[1] + boss[5]
                                print(f"{boss[0]} healed for {boss[5]} HP!")
                        heroTurn = True

def enCountOrganize(countSkim: str) -> str:
        """This function removes the access text from the counter line in the above code and displays only the amount of enemies."""
        begin = str(countSkim).index("{")
        end = str(countSkim).index("}")

        begin = begin + 1

        return str(countSkim)[begin:end]