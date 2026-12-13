def URL_Analyzer():
    import re, ipaddress, urllib.parse
    print("Physing URL Analyzer\n")
    Original=input("Enter URL You want to check: ")
    Original=Original.strip()
    Original=Original.lower()
    Length=len(Original)
    Risk_Score=0
    Parts=re.split(r"[/\s-]", Original)
    Risk_Level=['Less Risk', 'Risky', 'Dangerous']
    host=urllib.parse.urlparse(Original).hostname
    if Original=="": 
        print("You typed space, enter URL")
    elif not Original.startswith(('http://','https://')) or host is None:
        print("Enter correct URL")
    else:
    
        Risk_Score=HTTP_Check(Parts, Risk_Score)
        Risk_Score=IP_Checker(host, Risk_Score)
        Risk_Score=Suspicious_Keyword(Parts, Risk_Score)
        Risk_Score=Special_Character(Original, Risk_Score)
        Risk_Score=Differnt_Length(Length, Risk_Score)
        Risk_Score=Subdomain(host, Risk_Score)
        Riskk=Triggered_Warning(Risk_Score, Risk_Level)
        
        print(Riskk)
        print("Total Suspicious_Indicator:", Risk_Score ," out of 8")
        
        return Risk_Level
def IP_Checker(host,Risk_Score):
    import ipaddress, urllib.parse
    try:
        ipaddress.ip_address(host)
        Risk_Score+=2
        print("Warning: URL contains IP address instead of domain name")
    except ValueError:
        pass
    return Risk_Score

def Subdomain(host,Risk_Score):
    Subb=host.split('.')
    length_Subdomain=len(Subb)-2
    if length_Subdomain>=4:
        Risk_Score+=1
        print("Warning: URL contains too many subdomain. It can be physicing URL")
    return Risk_Score
        
    
def Differnt_Length(Length, Risk_Score):
    if Length>80:
        Risk_Score+=1
        print("Waring: URL is too long. It may contain path of malicious web page")
    return Risk_Score
    
def Triggered_Warning(Risk_Score, Risk_Level):
    print("\n\nOverall Analysis: \n")
    if Risk_Score<=1:
        print("URL is have less risk 🟢")
        Riskk=Risk_Level[0]
    elif Risk_Score>=2 and Risk_Score<=4:
        print("URL can be risky, please check the URL 🟡")
        Riskk=Risk_Level[1]
    else:
        print("Warning: URL can be dangerous, Do not click 🔴")
        Riskk=Risk_Level[2]
    return Riskk
       
    
def HTTP_Check(Parts, Risk_Score):
    if Parts[0]=='http:':
        Risk_Score+=1
        print("Warning: URL is not secure (HTTP instead of HTTPS)")
    return Risk_Score

def Suspicious_Keyword(Parts, Risk_Score):
    y=False
    for x in Parts:
        if 'secure'in x or 'login' in x or 'signin' in x or 'account' in x or 'update' in x or 'verify' in x:
            y=True
            print("Warning: URL contains suspicious keywords: " + x)
    if y==True:
        Risk_Score+=1
    return Risk_Score

def Special_Character(Original, Risk_Score):
    y=False
    for x in Original:
        if x=='@' or x=='`' or x=='~' or x=='^' or x=='&' or x=='*':
            print("Warning: URL contains suspicious characters " + x)
            y=True
    if y==True:
        Risk_Score+=2
    return Risk_Score
    
URL_Analyzer()