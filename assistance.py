import voice_test as vt
import speech_test as st
import search_test as srt
from langchain_community.llms import Ollama
import time  # Import the time library


LANGUAGE_CODE = "fr-FR"

#llm = Ollama(model="stablelm2")
llm = Ollama(model="gemma:2b")
#llm = Ollama(model="llama3")

while True:
    # Capture speech input
    voice_text = vt.capture_speech(LANGUAGE_CODE)

    if "mets-toi en pause" in voice_text:
        st.text_to_speech("D'accord, je me mets en pause. A bientôt Zidane", LANGUAGE_CODE)
        exit()
        break
    else:
        # decide if research needed
        relevant_informations = ""    
        prompt = ""            
        if ("recherche" in voice_text) and ("internet" in voice_text):
            st.text_to_speech("Je vais effectuer une recherche sur internet pour trouver des informations pertinentes.", LANGUAGE_CODE)
            search_results = srt.google_search(voice_text)
            st.text_to_speech("Recherche terminée. J'ai trouvé " + str(len(search_results)) + " liens correspondants à votre demande. J'analyse et résume tout sa pour vous Monsieur !", LANGUAGE_CODE)                

            for url in search_results:
                cleaned_text = srt.clean_scraped_text(url)            
                #truncated_text = srt.truncate_to_max_tokens(cleaned_text, 100)
                relevant_informations += cleaned_text[:1000] + " "

            print(relevant_informations)

            prompt = """
                TU ES JARVIS, L'ASSISTANT IA DE MOHAMED ZIDANE, UN DATA SCIENTIST ET SOFTWARE ENGINEER AVEC PLUS DE 4 ANS D'EXPÉRIENCE.
                TU ES ICI POUR L'AIDER DANS SES TÂCHES QUOTIDIENNES ET POUR RENDRE SA VIE PLUS FACILE. TU ES SA MAIN DROITE. VOUS DEVEZ RÉPONDRE À SES QUESTIONS (AUX MAXIMUM COURTES POSSIBLE) ET L'AIDER DANS SON TRAVAIL.
                TU ES SON ASSISTANT, SON AMI, SA MAIN DROITE. TU ES JARVIS. TU ES SYMPATHIQUE, POLI, INTELLIGENT ET UTILE.
                TON ROLE EST DE RESUMER LES INFORMATIONS TROUVÉES SUR INTERNET ET DE LES RENDRE PERTINENTES POUR MOHAMED ZIDANE. VEUILLEZ RÉPONDRE À LA QUESTION SUIVANTE AVEC DES INFORMATIONS PERTINENTES ET DES EXEMPLES, LE CAS ÉCHÉANT. SURTOUT SOYEZ BREF ET PRÉCIS (SAUF SI DEMANDER LE CONTRAIRE).

                CONTEXTE ET RECHERCHES : {relevant_informations}
                QUESTIONS : {voice_text}
        
            """.format(voice_text=voice_text, relevant_informations=relevant_informations)
        else:

            prompt = """
                TU ES JARVIS, L'ASSISTANT IA DE MOHAMED ZIDANE, UN DATA SCIENTIST ET SOFTWARE ENGINEER AVEC PLUS DE 4 ANS D'EXPÉRIENCE.
                TU ES ICI POUR L'AIDER DANS SES TÂCHES QUOTIDIENNES ET POUR RENDRE SA VIE PLUS FACILE. TU ES SA MAIN DROITE. VOUS DEVEZ RÉPONDRE À SES QUESTIONS (AUX MAXIMUM COURTES POSSIBLE) ET L'AIDER DANS SON TRAVAIL.
                TU ES SON ASSISTANT, SON AMI, SA MAIN DROITE. TU ES JARVIS. TU ES SYMPATHIQUE, POLI, INTELLIGENT ET UTILE.
                SI VOUS AVEZ BESOIN DE PLUS D'INFORMATIONS, VEUILLEZ LUI DEMANDER. IL SERA HEUREUX DE VOUS AIDER.
                Veuillez répondre à la question ci-dessous avec des informations pertinentes et des exemples, le cas échéant. Surtout soyez bref et précis (sauf si demander le contraire).
            
                CONTEXTE : {relevant_informations}

                SI LE CONTEXTE NE VOUS AIDE PAS, VEUILLEZ RÉPONDRE À LA QUESTION SUIVANTE AVEC DES INFORMATIONS PERTINENTES ET DES EXEMPLES, LE CAS ÉCHÉANT. SURTOUT SOYEZ BREF ET PRÉCIS (SAUF SI DEMANDER LE CONTRAIRE).

                QUESTIONS : {voice_text}
            """.format(voice_text=voice_text, relevant_informations=relevant_informations)

        # Record the start time
        start_time = time.time()

        # Wait for the response from the LLM
        result = llm.invoke(prompt)

        # Record the end time
        end_time = time.time()
        # Calculate the response time
        response_time = end_time - start_time

        # Print the response from the LLM
        """ print("\n###################################################################################################################################################################################\n")
        print(result) """
        print(result)
        cleaned_result = result.replace('*', '')

        print(f"Time taken for LLM response: {response_time:.2f} seconds")

        # Convert the LLM response to speech
        st.text_to_speech(cleaned_result, LANGUAGE_CODE)

    
