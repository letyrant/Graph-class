# Graph-class
A graph class with insinde Djikstra algorithm configure.



# Modélisation

Le diagramme de classe UML suivant présente un modèle des graphes orientés et pondérés. Ici, les méthodes ne sont pas encore détaillées. 

```mermaid
classDiagram
    direction LR
    
    class Graphe{
        nom: str
    }

    class Arc{
        poids: int
    }

    class Sommet{
        nom: str
    }

    Graphe "1" -- "*" Arc: contient
    Graphe "1" -- "*" Sommet: contient
    Arc "*" -- "1" Sommet: source
    Arc "*" -- "1" Sommet: destination
```

<br />

Ce diagramme explique qu'une instance de la classe Graphe est en relation avec plusieurs instances de la classe Sommet et plusieurs instances de la classe Arcs, et qu'une instance de la classe Arc est en relation, nommée source, avec exactement une instance de la classe Sommet et qu'une instance de la classe Sommet destination.


Le diagramme suivant fait apparaitre les méthodes associées à la classe Graphe qui sont attendues du projet. Chacun et chacune sera libre d'ajouter les méthodes supplémentaires qui lui sembleront utiles. Pour les futurs utilisateurs et utilisatrices de votre code, l'interface de programmation (API pour *Application Programming Interface* en anglais) est celle de la classe Graphe. Cela signifie que les méthodes de la classe Graphe doivent être scrupuleusement respectées et servent de cahier de charge au projet.


```mermaid
classDiagram
    direction LR
    Graphe "1" -- "*" Arc: contient
    Graphe "1" -- "*" Sommet: contient
    Arc "*" -- "1" Sommet: destination
    Arc "*" -- "1" Sommet: source

    class Graphe{
        nom: str
        sommet (dict) : dict
        weight (dict) : dict
        ajouter_sommet(nom: str): None
        ajouter_arc(nom_source: str, nom_dest: str, poids: int): None
        changer_nom(nom: str): None
        rapport_textuel(): str
        rapport_html(): str
        rapport_html_enrichie(type_methode : str): str
        initialiser_avec_dict(donnee: dict): None
        initialiser_avec_fichier(nom_fichier: str): None
        sauver_dans_fichier(nom_fichier: str): None
        dijkstra(nom_sommet_depart: str): Graphe
        chemin(pred : depart : Sommet ou str, arrive : Sommet ou str): list  @staticmethod
        __init__(nom : str) : None
        __str__(): str
        __repr__(): str
        _analyse(): Tuple
        _svg(pred : depart : Sommet ou str, arrive : Sommet ou str): fichier svg brut
        _png(pred : depart : Sommet ou str, arrive : Sommet ou str): str
    }

    class Arc{
        poids: int
        __init__(nom : str) : None
        __eq__(autre: Sommet): Bool
        __hash__(): int
        __repr__(): str
    }

    class Sommet{
        nom : str
        __init__(source : Sommet, destination : Sommet, poids : int) : None
        __str__(): str
        __repr__(): str
    }
```
