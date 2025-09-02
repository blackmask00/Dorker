from googlesearch import *
import os,requests,pyfiglet
from colorama import Fore
G = Fore.GREEN
B = Fore.BLUE
Y = Fore.YELLOW
R = Fore.RED
W= Fore.WHITE
C = Fore.CYAN
M = Fore.MAGENTA
logo = pyfiglet.figlet_format(" Black Masked ")
print (G+logo+R+'\n𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃》Black hat《𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃𝄃𝄃𝄂𝄂𝄀𝄁𝄃𝄂𝄂𝄃')
token=input(B+"》☆ set token Bot  ::  "+W)
id=input(B+" 》☆ id   ::  "+W)
dead=input(Y+"》 ☆ add Dork search ::  "+W)
for url in search(dead,stop = 300):
	if "http://" in url:
		print (C+url)
		d=f" Sucess dork SQL Found  \n{url}"
		requests.get(f'https://api.telegram.org/bot{token}/sendMessage?chat_id={id}&text={d}')
