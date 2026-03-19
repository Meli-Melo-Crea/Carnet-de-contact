contacts = []  #On créer un container pour accueillir les inputs user

menu_actif = True  #Pour activer le menu

while menu_actif: #Ici c'est pour afficher un menu avec des choix pour l'utilisateur
    print("1. Ajouter un contact")
    print("2. Afficher la liste des contacts")
    print("3. Rechercher un contact")
    print("4. Supprimer un contact")
    print("5. Modifier un contact")
    print("6. Quitter")

    choix = input("Que voulez-vous faire ? (1,2,...) ") #Ici on demande le choix de l'utilisateur

    if choix == "1": #Ici c'est pour ajouter un contact
        numero = input("Quel est le numero de téléphone ? ")
        nom = input("Quel est le nom du contact ? ")
        prenom = input("Quel est le prenom du contact ? ")
        mail = input("Quel est l'email du contact ? ")
        contacts.append({"téléphone": numero, "nom": nom.upper(), "prenom": prenom.capitalize(), "mail": mail.lower()})
    elif choix == "2": #Ici c'est pour afficher la liste des contacts
        if contacts == []:
            print("Aucun contact")
        else:
            for contact in contacts:
                print(f"{contact['téléphone']} - {contact['nom']} {contact['prenom']} - {contact['mail']}")
    elif choix == "3": #Ici c'est pour rechercher un contact
        rechercher = input("Quel est le nom ou le prenom du contact ? ")
        trouver = False
        for contact in contacts: #Ici on cherche le contact
            if contact["nom"] == rechercher or contact["prenom"] == rechercher:
                print(f"{contact['téléphone']} - {contact['nom']} {contact['prenom']} - {contact['mail']}")
                trouver = True
        if trouver == False : #Ici on affiche un message si le contact n'est pas trouvé
            print("Contact introuvable")
    elif choix == "4": #Ici, l'user va pouvoir supprimer
        rechercher = input("Qui souhaitez vous supprimer de votre liste de contact ? ")
        trouver = False
        for contact in contacts: #Ici on cherche le contact
            if contact["nom"] == rechercher or contact["prenom"] == rechercher:
                print(f"{contact['téléphone']} - {contact['nom']} {contact['prenom']} - {contact['mail']}")
                trouver = True
                contacts.remove(contact)
        if trouver == False : #Ici on affiche un message si le contact n'est pas trouvé
            print("Contact introuvable")
    elif choix == "5": #Ici, l'user va pouvoir modifier
        rechercher = input("Qui souhaitez vous modifier de votre liste de contact ? ")
        trouver = False
        for contact in contacts: #Ici on cherche le contact
            if contact["nom"] == rechercher or contact["prenom"] == rechercher:
                print(f"{contact['téléphone']} - {contact['nom']} {contact['prenom']} - {contact['mail']}")
                trouver = True
                numero = input("Quel est le numero de téléphone ? ")
                nom = input("Quel est le nom du contact ? ")                
                prenom = input("Quel est le prenom du contact ? ")
                mail = input("Quel est l'email du contact ? ")
                contact["téléphone"] = numero
                contact["nom"] = nom.upper()
                contact["prenom"] = prenom.capitalize()
                contact["mail"] = mail.lower()
        if trouver == False : #Ici on affiche un message si le contact n'est pas trouver
            print("Contact introuvable")
    elif choix == "6": #Ici c'est pour quitter le menu
        menu_actif = False