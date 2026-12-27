# import random 
# secret = random.randint(1,100)
# attempt =0

# print("guess the number between 1 to 100")
# while True:
#     guess = int(input("tell me your guessed number "))
#     attempt +=1
#     if guess==secret:
#         print(f"correct ! you guessed in {attempt}")
#     elif guess>secret:
#         print('too high')
#     elif guess<secret:
#         print('too low')
# import random
# score =0
# guess = input("' enter your head or tail (h/t)'")
# while guess == random.choice(['h' , 't']):
#     score+=1
#     print('correct ',score)
#     guess = input('Head or tails ?(h/t)')
# print('wrong! game over ', "final score" ,score)