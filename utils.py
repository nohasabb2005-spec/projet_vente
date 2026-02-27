def Session(mois):
    if mois in [12,1,2]:
        return 'Hiver'
    elif mois in [3,4,5]:
        return 'Printemps'
    elif mois in [6,7,8]:
        return 'été'
    else:
        return 'Automne'
    

def performance(rate):
    if rate>=0.3:
        return "Haute rentabilité"
    elif rate>=0.15:
        return "Rentabilité moyenne"
    else:
        return "Faible rentabilité"
