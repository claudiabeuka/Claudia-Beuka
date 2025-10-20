text="În 2025, România va trece la ora de iarnă, iar ceasurile vor fi date cu o oră înapoi. Această schimbare influențează ritmul zilnic și poate aduce efecte neașteptate asupra somnului și energiei."
lungime=len(text)
mijloc=lungime//2
partea1=text[:mijloc]
partea2=text[mijloc:]
partea1=partea1.upper()
partea1=partea1.strip()
partea2=partea2[::-1]
partea2=partea2.capitalize()
partea2=partea2.replace(".", "")
partea2=partea2.replace(",", "")
partea2=partea2.replace("!", "")
partea2=partea2.replace("?", "")
finish=partea1+" "+partea2
print(finish)
