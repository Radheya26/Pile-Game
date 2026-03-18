from colorama import Fore , Back
import pile_game_ai
import pyfiglet
import generate_pile as gp
import subprocess
import os

banner = """
____ ___ _     _____     ____    _    __  __ _____
|  _ \_ _| |   | ____|   / ___|  / \  |  \/  | ____|
| |_) | || |   |  _|    | |  _  / _ \ | |\/| |  _|
|  __/| || |___| |___   | |_| |/ ___ \| |  | | |___
|_|  |___|_____|_____|   \____/_/   \_\_|  |_|_____|

"""

banner2 = """
 _______  _______  _______  _______  _______ 
|       ||       ||   _   ||       ||       |
|_     _||    ___||  |_|  ||_     _||    ___|
  |   |  |   |___ |       |  |   |  |   |___ 
  |   |  |    ___||       |  |   |  |    ___|
  |   |  |   |___ |   _   |  |   |  |   |___ 
  |___|  |_______||__| |__|  |___|  |_______|

"""
ascii_banner = Back.RED+Fore.WHITE+pyfiglet.figlet_format("PILE  GAME")+Back.BLACK
#print(ascii_banner)


red = Fore.RED
cyan = Fore.CYAN
green = Fore.GREEN
yellow = Fore.YELLOW
blue = Fore.BLUE
white = Fore.WHITE


    

def check_play_again():
	play_again = input(Fore.BLACK +Back.YELLOW+"\n\tPlay again? Y/N ? : " + Back.BLACK + Fore.WHITE )
		
	if play_again == "Y" or play_again=="y":
		subprocess.run("clear")
		os.system("clear")
		#subprocess.run(["printf" ,"\033c"], shell=True)
		#import subprocess
        
#subprocess.run(["printf", "\033c"], shell=True)

        #print(Back.BLACK + Fore.BLACK)
		#print(ascii_banner)	
		#print(red ,"\n\n\n\n", "#"*59)
		#print("\n\n", "#"*59)
		
		main()
	else:
			
			end_banner = pyfiglet.figlet_format("Game OVER")
			print("\n\n\n",Back.BLACK+Fore.RED+end_banner+Fore.BLACK + Back.BLACK)
	

def main():
	print(banner)
	
	page1= [
		
	"	1. Human V/S AI \n\n" , 
		
	"	2. Human V/S Human \n\n" , 
		
	"	3. AI V/S AI \n\n" , 
		 
	"	Choose any option :- " ]

	page1[0] = yellow + page1[0]
	page1[1] = yellow + page1[1]
	page1[2] = yellow + page1[2]
	page1[3] = green + page1[3]
		   
	print("\n",page1[0] , page1[1] , page1[2] )
		
	option = int(input(page1[3]))
	
	
	if option == 1:
		#game_setup()
		pile_of = int(input("\n\tEnter Pile number : "))
		max_allowed = int(input("\n\tEnter Max allowed : "))
		
		game = gp.HumanVsAI(pile_of , max_allowed)
		game.play()
		check_play_again()
		
		
		
			
			
	elif option == 2:
		game = gp.HumanVsHuman(7 , 3)
		game.play()
		check_play_again()
			
	elif option == 3:
		game= gp.AiVsAi(7, 3)
		
		
		
main()