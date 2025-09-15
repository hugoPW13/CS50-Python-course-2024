import validators

# All the variables
def main():
    # Say hello to user / Introduction
    print("__________________________________________________________________________________________________________________")
    print("")
    print("Hello, in this cuestionary I'm going to do a little ID Card with you information!")
    # Name
    C()
    # Age
    S()
    # Country
    H()
    # Email
    O()
    # Gender
    Python()
    # Say goodbye :(
    print("")
    print(" · Thanks you for all the information!")
    print(" · Goodbye :)")
    print("______________________________________________________")
    # CS50p

# ..........................................................................................................................................................................

# Name:
def C():
    while True:
        name = input("1. What's your name?: ")
        # Remove whitespace from str
        name = name.strip()
        # Descapitalize user's name
        name = name.capitalize()
        try:
        # Remove other words
            # Abuse words
            if name == "Fuck" and "fuck" or name == "Fuck you" and "fuck you"  or name == "Dumb" and "dumb" or name == "Stupid" and "stupid" or name == "Nigga" and "nigga" or name == "Nigger" and "nigger" or name == "Berk" and "berk" or name == "Knob" and "knob" or name == "Motherfucker" and "motherfucker" or name == "Arsemonger" and "arsemonger" or name == "Ankle-biter" and "ankle-biter" or name == "Chav" and "chav":
                print(" · Eyy, what happens to you? 🤮")
                pass
            # Dirty words
            elif name == "Sets" and "sets" or name == "Sex" and "sex" or name == "Popo" and "popo" or name == "Pee" and "pee":
                print(" · Careful with you language 💩")
                pass

        # Welcome to...
            else:
                print("")
                print(" - Welcome to CS50's cuestionary,", name)
                print("____________________________")
                print("#  NAME:                   #")
                print("#                          #")
                print("#"  ,name)
                print("#                          #")
                print("#                          #")
                print("____________________________")
                print("")
                break
        except ValueError:
            pass

# Age:
def S():
        while True:
            try:
                # Prompt user's age
                age = int(input("2. How old are you?: "))

                # Negative numbers
                if age <= 0:
                    print(" · You can't have a negative age")
                    pass
                # Positive number
                # 1 / 17
                elif age >= 1 and age <= 17:
                    print("")
                    print("____________________________")
                    print("#  AGE:                    #")
                    print("#                          #")
                    print("#"  ,age)
                    print("#                          #")
                    print("#  You are soo young       #")
                    print("____________________________")
                    print("")
                    break
                # 18 / 30
                elif age >= 18 and age <= 30:
                    print("")
                    print("_______________________________")
                    print("#  AGE:                       #")
                    print("#                             #")
                    print("#"  ,age)
                    print("#                             #")
                    print("# You can do a lot of things! #")
                    print("_______________________________")
                    print("")
                    break
                # 31 / 50
                elif age >= 31 and age <= 50:
                    print("")
                    print("____________________________")
                    print("#  AGE:                    #")
                    print("#                          #")
                    print("#"  ,age)
                    print("#                          #")
                    print("#  Do you have family?     #")
                    print("____________________________")
                    print("")
                    break
                # 51 / 80
                elif age >= 51 and age <= 80:
                    print("")
                    print("_______________________________")
                    print("#  AGE:                       #")
                    print("#                             #")
                    print("#"  ,age)
                    print("#                             #")
                    print("# You know a lot of things!   #")
                    print("_______________________________")
                    print("")
                    break
                # 81 / 120
                elif age >= 81 and age <= 120:
                    print("")
                    print("_______________________________")
                    print("#  AGE:                       #")
                    print("#                             #")
                    print("#"  ,age)
                    print("#                             #")
                    print("#  -You don't afraid Death-   #")
                    print("_______________________________")
                    print("")
                    break
                # Other numbers that I don't care about them
                else:
                    print(" · Ja Ja Ja")
                    pass
            except ValueError:
                pass

# Country:
def H():
    while True:
        try:
            country = input("3. In what country do you live?: ")
        # Europe:

            # Spain
            if country == "Spain":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Olé 💃                  #")
                print("____________________________")
                print("")
                break
            # Portugal
            elif country == "Portugal":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Siuu!                  #")
                print("____________________________")
                print("")
                break
            # France
            elif country == "France":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Bonjour!               #")
                print("____________________________")
                print("")
                break
            # Albania
            elif country == "Albania":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  si jeni                 #")
                print("____________________________")
                print("")
                break
            # Andorra
            elif country == "Andorra":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   bon día                #")
                print("____________________________")
                print("")
                break
            # Armenia
            elif country == "Armenia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   բարև                   #")
                print("____________________________")
                print("")
                break
            # Austria
            elif country == "Austria":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Grüss Gott             #")
                print("____________________________")
                print("")
                break
            # Azerbaijan
            elif country == "Azerbaijan":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   salam                  #")
                print("____________________________")
                print("")
                break
            # Belarus
            elif country == "Belarus":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   прывітанне             #")
                print("____________________________")
                print("")
                break
            # Belgium
            elif country == "Belgium":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Quoi de neuf ?         #")
                print("____________________________")
                print("")
                break

            # Bosnia and Herzegovina
            elif country == "Bosnia and Herzegovina":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Zdravo                 #")
                print("____________________________")
                print("")
                break
            # Bulgaria
            elif country == "Bulgaria":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Zdraveite              #")
                print("____________________________")
                print("")
                break
            # Croatia
            elif country == "Croatia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Zdravo                  #")
                print("____________________________")
                print("")
                break
            # Cyprus
            elif country == "Cyprus":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   YAH-soo                #")
                print("____________________________")
                print("")
                break
            # Czech Republic
            elif country == "Czech Republic":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   ahoj                   #")
                print("____________________________")
                print("")
                break
            # Denmark
            elif country == "Denmark":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hvordan går det?        #")
                print("____________________________")
                print("")
                break
            # Estonia
            elif country == "Estonia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Tere hommikust!         #")
                print("____________________________")
                print("")
                break
            # Finland
            elif country == "Finland":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hei!                    #")
                print("____________________________")
                print("")
                break
            # Georgia
            elif country == "Georgia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Gamarjoba              #")
                print("____________________________")
                print("")
                break
            # Germany
            elif country == "Germany":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hallo                   #")
                print("____________________________")
                print("")
                break
            # Greece
            elif country == "Greece":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Yásas                   #")
                print("____________________________")
                print("")
                break
            # Hungary
            elif country == "Hungary":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Szervusz               #")
                print("____________________________")
                print("")
                break
            # Iceland
            elif country == "Iceland":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hæ                      #")
                print("____________________________")
                print("")
                break
            # Ireland
            elif country == "Ireland":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  dia duit                #")
                print("____________________________")
                print("")
                break
            # Italy
            elif country == "Italy":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   bonjourno              #")
                print("____________________________")
                print("")
                break
            # Kazakhstan
            elif country == "Kazakhstan":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Сәлем!                 #")
                print("____________________________")
                print("")
                break
            # Latvia
            elif country == "Latvia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Sveiki                 #")
                print("____________________________")
                print("")
                break
            # Liechtenstein
            elif country == "Liechtenstein":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Hallo                  #")
                print("____________________________")
                print("")
                break
            # Lithuania
            elif country == "Lithuania":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   sveiki                 #")
                print("____________________________")
                print("")
                break
            # Luxembourg
            elif country == "Luxembourg":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Moïen                  #")
                print("____________________________")
                print("")
                break
            # Macedonia
            elif country == "Macedonia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  здраво                  #")
                print("____________________________")
                print("")
                break
            # Malta
            elif country == "Malta":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Bonġu                  #")
                print("____________________________")
                print("")
                break
            # Moldova
            elif country == "Moldova":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   salut                  #")
                print("____________________________")
                print("")
                break
            # Monaco
            elif country == "Monaco":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Salut!                 #")
                print("____________________________")
                print("")
                break
            # Montenegro
            elif country == "Montenegro":
                print("Dobro jutro")
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Dobro jutro            #")
                print("____________________________")
                print("")
                break
            # Norway
            elif country == "Norway":
                print("Hallo")
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hallo                   #")
                print("____________________________")
                print("")
                break
            # Poland
            elif country == "Poland":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Witam                  #")
                print("____________________________")
                print("")
                break
            # Romania
            elif country == "Romania":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Buna ziua              #")
                print("____________________________")
                print("")
                break
            # Russia
            elif country == "Russia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   privet                 #")
                print("____________________________")
                print("")
                break
            # San Marino
            elif country == "San Marino":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   ciao                   #")
                print("____________________________")
                print("")
                break
            # Serbia
            elif country == "Serbia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   здраво                 #")
                print("____________________________")
                print("")
                break
            # Slovakia
            elif country == "Slovakia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Ahoj!                  #")
                print("____________________________")
                print("")
                break
            # Slovenia
            elif country == "Slovenia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  zdravo                  #")
                print("____________________________")
                print("")
                break
            # Sweden
            elif country == "Sweden":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Hej                    #")
                print("____________________________")
                print("")
                break
            # Switzerland
            elif country == "Switzerland":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Grüezi                 #")
                print("____________________________")
                print("")
                break
            # The Netherlands
            elif country == "The Netherlands":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   hallo                  #")
                print("____________________________")
                print("")
                break
            # Turkey
            elif country == "Turkey":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Merhaba                #")
                print("____________________________")
                print("")
                break
            # Ukraine
            elif country == "Ukraine":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Доброго ранку           #")
                print("____________________________")
                print("")
                break
            # United Kingdom
            elif country == "United Kingdom":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Hello, world :)        #")
                print("____________________________")
                print("")
                break
            # Vatican City
            elif country == "Vatican City":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Buongiorno             #")
                print("____________________________")
                print("")
                break


        # America

            # Argentina
            elif country == "Argentina":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   holá                   #")
                print("____________________________")
                print("")
                break
            # Brazil
            elif country == "Brazil":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   olá                    #")
                print("____________________________")
                print("")
                break
            # Chile
            elif country == "Chile":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  buen día                #")
                print("____________________________")
                print("")
                break
            # Colombia
            elif country == "Colombia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Hola, qué más          #")
                print("____________________________")
                print("")
                break
            # Peru
            elif country == "Peru":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Nǐ hǎo                 #")
                print("____________________________")
                print("")
                break
            # Venezuela
            elif country == "Venezuela":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  ¡épale!                 #")
                print("____________________________")
                print("")
                break
            # Canada
            elif country == "Canada":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hi                      #")
                print("____________________________")
                print("")
                break
            # Cuba
            elif country == "Cuba":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Asere, ¿qué bolá?       #")
                print("____________________________")
                print("")
                break
            # Dominican Republic
            elif country == "Dominican Republic":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  queloqué                #")
                print("____________________________")
                print("")
                break
            # Jamaica
            elif country == "Jamaica":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  ¿Wah gwaan?             #")
                print("____________________________")
                print("")
                break
            # Mexico
            elif country == "Mexico":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  ¿Qué tranza?            #")
                print("____________________________")
                print("")
                break
            # United States
            elif country == "United States":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Hello, good morning!    #")
                print("____________________________")
                print("")
                break
            # Belize
            elif country == "Belize":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Weh di go aan?          #")
                print("____________________________")
                print("")
                break
            # Costa Rica
            elif country == "Costa Rica":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Pura vida               #")
                print("____________________________")
                print("")
                break
            # El Salvador
            elif country == "El Salvador":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Hola                   #")
                print("____________________________")
                print("")
                break
            # Guatemala
            elif country == "Guatemala":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  La utz awach.           #")
                print("____________________________")
                print("")
                break
            # Honduras
            elif country == "Honduras":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Buiti binafi            #")
                print("____________________________")
                print("")
                break
            # Nicaragua
            elif country == "Nicaragua":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Ampah                   #")
                print("____________________________")
                print("")
                break
            # Panama
            elif country == "Panama":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Xopa                    #")
                print("____________________________")
                print("")
                break


        # Oceania

            # Australia
            elif country == "Australia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   G'DAY                  #")
                print("____________________________")
                print("")
                break
            # Fiji
            elif country == "Fiji":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   BULA                   #")
                print("____________________________")
                print("")
                break
            # Micronesia
            elif country == "Micronesia":
                print("Saludu")
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Saludu                  #")
                print("____________________________")
                print("")
                break
            # New Zealand
            elif country == "New Zealand":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Kia ora                 #")
                print("____________________________")
                print("")
                break
            # Tonga
            elif country == "Tonga":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Mālō e lelei            #")
                print("____________________________")
                print("")
                break


        # Asia

            # China
            elif country == "China":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   你好                   #")
                print("____________________________")
                print("")
                break
            # India
            elif country == "India":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   नमस्ते                   #")
                print("____________________________")
                print("")
                break
            # Iran
            elif country == "Iran":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  سلام                     #")
                print("____________________________")
                print("")
                break
            # Israel
            elif country == "Israel":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Shalom aleichem         #")
                print("____________________________")
                print("")
                break
            # Japan
            elif country == "Japan":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  こんにちは               #")
                print("____________________________")
                print("")
                break
            # Pakistan
            elif country == "Pakistan":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   سلام                    #")
                print("____________________________")
                print("")
                break
            # Palestine
            elif country == "Palestine":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Shalom aleichem         #")
                print("____________________________")
                print("")
                break
            # Saudi Arabia
            elif country == "Saudi Arabia":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   assalamulaikum         #")
                print("____________________________")
                print("")
                break
            # South Korea
            elif country == "South Korea":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  안녕 남쪽에서            #")
                print("____________________________")
                print("")
                break


        # Africa

            # Angola
            elif country == "Angola":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  oi                      #")
                print("____________________________")
                print("")
                break
            # Cameroon
            elif country == "Cameroon":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Bonjour                 #")
                print("____________________________")
                print("")
                break
            # Egypt
            elif country == "Egypt":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Ahalan                  #")
                print("____________________________")
                print("")
                break
            # Morocco
            elif country == "Morocco":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Salam                  #")
                print("____________________________")
                print("")
                break
            # Nigeria
            elif country == "Nigeria":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#   Kelou                  #")
                print("____________________________")
                print("")
                break
            # South Africa
            elif country == "South Africa":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  SANIBONANI              #")
                print("____________________________")
                print("")
                break
            # Uganda
            elif country == "Uganda":
                print("")
                print("____________________________")
                print("#  COUNTRY:                #")
                print("#                          #")
                print("#"  ,country)
                print("#                          #")
                print("#  Karibu                  #")
                print("____________________________")
                print("")
                break

            # All the rest
            else:
                print(" · That's not a country!")
        # Error
        except ValueError:
            pass


# Email
def O():
    while True:
        try:
            # Prompt user for email input
            email = input("4. What's your email? ")

            # Validate the email address using the validators library
            if validators.email(email):
                # Table
                print("____________________________")
                print("#  EMAIL:                  #")
                print("#                          #")
                print("#"  ,email)
                print("#                          #")
                print("#  Thank's :)              #")
                print("____________________________")
                print("")
                break
            # Say goodbye if the Email is brong
            else:
                print(" · That's email is not correct :(")
                pass
        # Error
        except ValueError:
            pass

# Table
def Python():
    while True:
        try:
            gender = input("5. What's your gender?: ")
            # Male
            if gender == "Male" or gender == "male":
                print("____________________________")
                print("#  GENDER: Male            #")
                print("#       ___________        #")
                print("#     /            /       #")
                print("#     !  !     !   !       #")
                print("#   __!  -------   !____   #")
                print("#                          #")
                print("#    Good morning sir      #")
                print("____________________________")
                print("")
                break
            # Female
            if gender == "Female" or gender == "female":
                print("____________________________")
                print("#  GENDER:  Female         #")
                print("#                          #")
                print("#   _____________________  #")
                print("#  !                     ! #")
                print("#  !      ---------      ! #")
                print("#  !     !  ·   ·  !     ! #")
                print("#  !     !   ---   !     ! #")
                print("#  ------           ------ #")
                print("#                          #")
                print("#    Good morning madam    #")
                print("____________________________")
                print("")
                break

            # Other genders that I don't care about them
            else:
                print(" · I don't found that gender!")
                pass
        except ValueError:
            pass

# Test main
if __name__ == "__main__":
    main()
