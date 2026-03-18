from colorama import Fore , Back
import pile_game_ai as ai

red = Fore.RED
cyan = Fore.CYAN
green = Fore.GREEN
yellow = Fore.YELLOW
blue = Fore.BLUE
white = Fore.WHITE



def is_valid(pile_of , max_allowed ,num):
		if (num <= max_allowed and num >0 and num <=pile_of):
		    return True
		else:
		    return False
	
	    
	    

class HumanVsHuman:
	
	def __init__(self , pile_of , max_allowed):
		self.pile_of = pile_of
		self.max_allowed = max_allowed
	
	def update(self , inp):
		self.pile_of = (self.pile_of - inp)
		print(white+"\n\tRemaining pile ... ",self.pile_of)
	
	def print_stuff(self):
		print(red , "\n\tTotal pile ... " ,yellow, self.pile_of , " 💎 \n")
		print(red ,"\tMax take in 1 chance : ",yellow,  self.max_allowed)
		
	def winner(name):
		print(green+"\n\tWinner .... "  ,name+" !!"+white)	
	
	def play(self):
		HumanVsHuman.print_stuff(self)
		player1_inp = 0
		player2_inp = 0
		
		while True:
			
			#print(self.pile_of)
			
			player1_inp = int(input(cyan+"\n\tPlayer 1 : "))
			
			
			if player1_inp <= self.max_allowed & player1_inp !=0 & player1_inp < self.pile_of:
				
				HumanVsHuman.update(self,player1_inp)
				
				
				if self.pile_of == 0:
					HumanVsHuman.winner("\tPlayer1")
					break
			
			else:
				player1_inp = int(input("\n\tPelase input a valid number : "))
				HumanVsHuman.update(self,player1_inp)
			
			player2_inp = int(input(cyan+"\n\tPlayer 2 : "))
			
			if player2_inp <= self.max_allowed & player2_inp  !=0 & player2_inp <= self.pile_of:
				HumanVsHuman.update(self,player2_inp)
				
				
				if self.pile_of ==0:
					HumanVsHuman.winner("Player2")
					break
				
			
			else:
				player2_inp = int(input("\n\tPelase input a valid number : "))
				HumanVsHuman.update(self,player2_inp)
		
		
	
	
		
		
		
	
############################	
		
		
############################



	
class HumanVsAI:
	
	def __init__(self , pile_of , max_allowed):
		self.pile_of = pile_of
		self.max_allowed = max_allowed
		self.ai = ai.pile_ai()
	
	
	    
		    
		 
		
		
	def update(self , inp):
		self.pile_of = (self.pile_of - inp)
		print(white+"\n\tRemaining pile ... ",self.pile_of)
		
		
		
		
	def print_stuff(self):
		print(red , "\n\tTotal pile ... " , yellow , self.pile_of , " 💎 \n")
		print(red ,"\tMax take in 1 chance : ",yellow , self.max_allowed)
		
		
		
		
	def winner(name):
		print(green+"\n\tWinner .... "  ,name+" !!"+white)
		
		
		
		
	def play(self):
		HumanVsAI.print_stuff(self)
		
		while True:
			#print(self.pile_of)
			player_inp = int(input(cyan+"\n\tPlayer : "))
			
			if is_valid(self.pile_of , self.max_allowed , player_inp):
				
				HumanVsAI.update(self,player_inp)
			else:
				while True:
				    
				    player_inp = int(input("\n\tPlease input a valid number : "))
				    if is_valid(self.pile_of , self.max_allowed, player_inp):
				        HumanVsAI.update(self,player_inp)
				        break
				    else:
				        continue
				
				
				
				
			#HumanVsAI.update(self,player_inp)
			if self.pile_of == 0:
				HumanVsAI.winner("\tPlayer1")
				break
			
			
				#HumanVsAI.update(self,player_inp)
			
			ai_inp = self.ai.predict_next_move(self.pile_of , self.max_allowed)
			
			print(cyan ,"\n\tAI : " , ai_inp)
			
			HumanVsAI.update(self,ai_inp)
			if self.pile_of ==0:
					HumanVsAI.winner("AI")
					break
			
			
		
		
		
	
	
			
					
		
				

if __name__ == "__main__":
	
	game = HumanVsHuman(7 , 3)

	ai = pile_game_ai.pile_ai()