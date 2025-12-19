import random
#affiche "hello ,world!"
print("hello,world!")

#efftuez des operation mathematique
result = 2 + 7
print(result) #affiche "g"

#boucle et listes
for filieres in filiere:
    print(filiere)
    #variable_un  et variable_deux sont de type str (chaine de caractere)
    variable_un ='apostrophes'
    variable_deux ='guillemets'

    #age est une variable de type str !
    age = "j'ai 26 ans" #avec guillemets doubles
    age = 'J\'ai 26ans' #avec guillemets simples

    #vous pouvez utilises des guillemetssimples ou doubles.
    #Vous pouvez egalement ecrire des chaines de caracteresur plusieur lignes en utlisant trois guillements au lieu d'un seul 
    longue_phrase = '''Bonjour,
    bienvenue sur Docstring,
    ce glossaire sur les chaines de caracteres
    '''
    #les chaines de caractere etant des sequences de caractere on peut accedea un element en utilisant les crochets et la position de l'element dans la chaine de caractere
    
    site = 'docstring'
    
    print(site[0]) #d
    print(site[4]) #t

    site = 'docstring'

    print(site[0:3]) #'doc'
    print(site[3:])  #'string'
    print(site[1::2]) #'osrn'

#MODIFICATION DES CHAINES DE CARACTERES
    site = 'docstring'
    site[2:] = 'py' #type error: 'str'object does not support item assignment
