
#blueberrey.py

import os 
import time
import random
import sys
import colorama

BLACK   = "\033[30m"
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[93m"
BLUE    = "\033[34m"
PURPLE  = "\033[35m"
CYAN    = "\033[36m"
WHITE   = "\033[37m"
ORANGE  = "\033[38;5;208m"
RESET   = "\033[0m"

# تجربة التشكيلة

logo1 =""" 
                                                                    
                         .';;,,'''...                                                     
                         .;llcccccc:;,'..                .....''..                        
                         .,lllcc::lllc::;'.         ..';:cclllll;.                        
                          .:llllc:;,:lllc:;'.    .',:cllllllllll'                         
                           'clllllc;'',cll:;'...';cllllc:cclllo:.                         
                           .';:clllll;'.':c;,,',;cll:;;:clc:;,,..   """   
logo2 = """                     .....''....';clc:,..............,cc;'...........                     
                  ...''''''',;;,...'.....''''''''.........''''cdldk:'..                   
                 ..'lxllc,'',:;,.....''''''''''''''''.....''''o0dlkOl,'..                 
                ..;dkdoOk;'''''....''''''''';:c;'''''''.....',okxkkd:,''..                
               ...;oxkxkx:''''...',;;,''''',dKX0o:;,,'''.....'',;lc',;;,..                
               ..''':dl;;,'''...',:cc;,',;lkOxxxdkK0d;'''....''''''',::,'..               
                ..'''''''''''...'',,,,'':kNNl.'l::K0:'''''....''''''',,'..                
                ..'''''''''''...''''''''';d0kooccxXk,'''''....''''''''''..                
                 ...'''''''''...'''''''''',xWWNkxO0k:''''.....'''''''''..                 
                   ...'''''''...'''''''''''cooc;,',,,''''.....''''''...                   
                      ........ ..'''''''''''''''''''''''...  .......                      
                                ..'''''''''''''''''''''...                                
                                 ...'''''''''''''''''....                                 
                                    ...''''''''''''...
                                       ............                               """ 
logo3 = """
        [BLUE BERRY]                   ============           [IP - MAC - NAME]
                This is a tool to change your private information and hide the
        real information of the device, such as Mac Address, IP Address, and device name"""

print(GREEN +  logo1 + RESET)
print(PURPLE + logo2 + RESET)
print(RED + logo3 + RESET)
#--------------------------
def run_tool():
        time.sleep(0.5)
        t1 = ("[*]Hello,Mac,IP,name  will be changed")
        t2 = ("[+]Please wait...")
        t3 = ("[+]the device nmae is changed")
        t4 = ("[+]the deiice name has changed")
        t5 = ("[+]ip address is changed")
        t6 = ("[+]ip address has changed")
        t7 = ("[+]mac address is changed")
        t8 = ("[+]mac address has changed")
       
        print(BLUE + t3 + RESET)
        time.sleep(1)
        os.system("sudo hostnamectl set-hostname HP-DeskJet-2700-series ")
        time.sleep(0.3)
        print(BLUE + t4 + RESET)
        time.sleep(1)
        print(BLUE + t5 + RESET)
        time.sleep(1)
        os.system("sudo ip addr flush dev eth0 && sudo ip addr add 192.168.1.20/24 dev eth0")
        time.sleep(1)
        print(BLUE + t6 + RESET)
        time.sleep(1)
        print(BLUE + t7 + RESET)
        os.system("sudo ifconfig eth0 down && sudo ifconfig eth0 hw ether 3C:D9:2B:$(openssl rand -hex 3 | sed 's/\\(..\\)/\\1:/g; s/.$//') && sudo ifconfig eth0 up")
        time.sleep(1)
        print(BLUE + t8 + RESET)
        time.sleep(1)
        print("[+]Done")

if __name__ == "__main__":
        run_tool()
