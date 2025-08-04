
select_version = input("Traditional or Auto?\n>").lower()
if select_version == "traditional":
	import rockpaperscissors
	rockpaperscissors.splash_screen()
elif select_version == "auto":
	import faster_auto_rockpaperscissors
	faster_auto_rockpaperscissors.start_game()


"""
if __name__ == "__main__":
	#tictactoe.splash_screen()
	faster_auto_tictactoe.start_game()
"""
