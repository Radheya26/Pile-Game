#import numpy as np
import random


class pile_ai:
	
	def predict_next_move(self , p , m):
		
		if p <= (2*m + 1) and p > (m+1):
			t = (p - m - 1)
			
		elif p > (2*m + 1):
			t = m
		
		elif p <= m:
			t = p
		
		else:
			t= random.randint(1 , m)
			
		return t
		
	
	
#ai = pile_ai()
#print(ai.predict_next_move(5,2))
		