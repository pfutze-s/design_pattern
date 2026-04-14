class ClasseGuerreiro:
    habilidades = {"ataque": "10", "defesa": "8"}

    def apresentar(cls):
        print(f"Sou um guerreiro! Tenho um forte ataque de {cls.habilidades["ataque"]} e uma defesa de {cls.habilidades["defesa"]}!")

class ClasseMago:
    habilidades = {"ataque": "15", "defesa": "3"}

    def apresentar(cls):
        print(f"Contemplem o mago com seus poderes! Tenho um ataque de {cls.habilidades["ataque"]} e uma defesa de {cls.habilidades["defesa"]} e mais vários incríveis poderes")

def criar_char(classe):
    classes = {"guerreiro": ClasseGuerreiro, "mago": ClasseMago}
    char = classes.get(classe)
    if not char:
        raise ValueError(f"Classe {classe} não existe!")
    return char()

char1 = criar_char("guerreiro")
char2 = criar_char("mago")

char1.apresentar()
char2.apresentar()

char3 = criar_char("ladino")