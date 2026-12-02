"""Une petite calculatrice pour s'entraîner aux conflits git."""


def addition(a, b):
    return a + b


def soustraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    return a / b


def afficher_resultat(operation, resultat):
    print("Résultat de " + operation + " : " + str(resultat))


if __name__ == "__main__":
    afficher_resultat("addition", addition(2, 3))
    afficher_resultat("division", division(10, 2))
