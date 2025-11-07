def langage_utilise(langage):
    if langage == 'JavaScript':
        return 'Tu es un developpeur web'
    elif langage == 'python':
        return 'Tu es un developpeur IA'
    elif langage == 'java':
        return 'Tu es un developpeur logiciel'
    elif langage == 'reactjs':
        return 'Tu es un developpeur mobile'
    else:
        return 'Un jour je serais le meilleur développeur...'
langage = input('Choisissez un nom de langage:')
print (langage_utilise(langage))