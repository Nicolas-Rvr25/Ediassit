from google import genai
import test_flash_final_2
import test_qcm_final
import random
from subprocess import call
from importlib import reload
import info_qcm
import os
from dotenv import load_dotenv

load_dotenv()
HEADERS = os.environ["HEADERS"]
API_KEY = os.environ["API_KEY"]


headers = {"Authorization": HEADERS}
url ="https://api.edenai.run/v2/text/generation"

client = genai.Client(api_key=API_KEY)

def mode_ia_flash(n, text, acces):
    """
    le mode_ia_flash sert à creer des les questions et les reponses pour les flashcards
    :param n:
    :param text:
    :param acces:
    :return:
    """
    Liste=[]
    prompt = f"Vous êtes un expert de l'apprentissage. Dans le but de tester les connaissances d'un utilisateur sur un cours, donnez-moi "+n+" question(s) AVEC LA REPONSE COURTE (30 CARACTÈRES MAXIMUM) A CHACUNE D'ELLE (sans écrire 'réponse:') du mettra entre guillemets la question ainsi que la réponse en se basant UNIQUEMENT sur ce texte/cours :"+text ,
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    result = response.text
    print(result)
    try :
        fichier = open(acces+".odt","a", unicode="UTF-8", encoding="UTF-8")
        fichier.write(result)
        fichier.close()
    except:
        pass
    for i in range(int(n)):
        result = result[result.find('"')+1:]
        Liste.append({})
        Liste[i]["question"]=result[0:result.find('"')]
        result = result[result.find('"')+1:]
        result = result[result.find('"')+1:]
        Liste[i]["réponse"]=result[0:result.find('"')]
        result = result[result.find('"')+1:]
    print(Liste)
    test_flash_final_2.flashcard(Liste)

def mode_ia_qcm(n_q, text, acces):
    """
    le mode_ia_flash sert à creer des les questions et les reponses pour les flashcards
    :param n_q:
    :param text:
    :param acces:
    :return:
    """
    n_r = str(3)
    Liste=[]
    prompt = f"Vous êtes un expert de l'apprentissage. Dans le but de tester les connaissances d'un utilisateur sur un cours, donnez-moi "+n_q+" question(s) AVEC "+n_r+" RÉPONSE (30 CHARACTÈRES) avec une ASTÉRISQUE après la bonne réponse (sans écrire 'réponse:') mettre des guillemet entre chaque question et chaque réponse DE PLUS CHAQUE QUESTION DOIT FINIR PAR UN POINT D'intérogation '?' en se basant UNIQUEMENT sur ce texte/cours :"+text ,
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    result = response.text
    fichier = open(acces + ".odt", "a")
    fichier.write(result)
    print(result)
    fichier.close()
    for i in range(int(n_q)):
        liste_choix_aléatoire = [0,1,2]
        result = result[result.find('"')+1:]
        Liste.append({"choix":[]})
        Liste[i]["question"]=result[0:result.find('?')+1]
        result = result[result.find('"')+1:]
        for d in range(3):
            result = result[result.find('"')+1:]
            Liste[i]["choix"]=[result[0:result.find('"')]]+Liste[i]["choix"]
            result = result[result.find('"')+1:]
        for elt in Liste[i]["choix"]:
            if '*' in elt:
                Liste[i]["reponse"]=elt[:elt.find('*')]
                Liste[i]["choix"]= [elt[:elt.find('*')]]+Liste[i]["choix"]
                Liste[i]["choix"].remove(elt)
        indice = random.randint(0,2)
        Liste[i]['choix'][0], Liste[i]['choix'][indice] = Liste[i]['choix'][indice], Liste[i]['choix'][0]

    fichier = open("info_qcm.py", "a", encoding="utf-8")
    fichier.write("\nliste_qcm = ")
    fichier.write(str(Liste))
    fichier.close()
    reload(info_qcm)
    call([ 'py', 'test_qcm_final.py'])