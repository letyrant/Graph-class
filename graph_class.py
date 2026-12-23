
import json
import html
import graphviz
import IPython.display

 
 
class Graphe():
    """Graphe orienté et pondéré.
 
    Les poids des arcs sont positifs ou nuls (condition requise par Dijkstra).
 
    Attributs :
        nom (str) : nom du graphe.
        sommet (dict) : dictionnaire {nom (str) : Sommet}.
        weight (dict) : dictionnaire {(nom_source, nom_dest) : poids}.
 
    Méthodes :
        ajouter_sommet(nom) : ajoute un sommet et le renvoie.
        ajouter_arc(source, destination, poids) : ajoute un arc pondéré.
        changer_nom(nom) : change le nom du graphe.
        rapport_textuel() : renvoie une description du graphe en texte.
        rapport_html() : renvoie une description du graphe en HTML via rapport_html_enrichie.
        rapport_html_enrichie(type_methode): renvoie une description du graphe en HTML par image svg ou png selon la methode souhaitée.
        initialiser_avec_dict(donnee) : remplit le graphe depuis un dictionnaire.
        initialiser_avec_fichier(nom_fichier) : remplit le graphe depuis un
            fichier JSON.
        sauver_dans_fichier(nom_fichier) : sauvegarde le graphe dans un fichier.
        dijkstra(depart) : renvoie l'arborescence des plus courts chemins
            depuis le sommet de départ.
        chemin(pred, depart, arrive) : (méthode statique) reconstruit un chemin
            à partir du dictionnaire des prédécesseurs.
            
    Méthodes internes :
        _analyse() : distances minimales entre tous les couples de sommets,
            plus grande de ces distances et couples qui la réalisent.
        _svg(pred, depart, arrive) : renvoie l'image SVG du graphe (texte).
        _png(pred, depart, arrive, nom_fichier) : crée l'image PNG du graphe
            et renvoie la balise <img> correspondante.
    """
 
    def __init__(self, nom="graphe_vide"):
        """
        Crée un graphe vide.
 
        Parameters
        ----------
        nom : str, optional
            Nom du graphe. Converti en str s'il ne l'est pas.
            Par défaut "graphe_vide" si rien n'est mis.
 
        Returns
        -------
        None.
 
        Créer les attributs
        -------
            - weight (dict) : dictionnaire {(nom_source, nom_dest) : poids}
            - sommet (dict) : dictionnaire {nom (str) : Sommet}
            - nom (str) : nom du graphe.
 
        """
        if type(nom) != str:
            nom = str(nom)
        self.nom = nom
        self.sommet = {}
        self.weight = {}
 
    def ajouter_sommet(self, nom):
        """
        Ajoute un sommet au graphe s'il n'existe pas déjà.
 
        Parameters
        ----------
        nom : str
            Nom du sommet. Converti en str s'il ne l'est pas.
 
        Returns
        -------
        Sommet
            Le sommet portant ce nom (le sommet existant si le nom était
            déjà présent, sinon le sommet nouvellement créé).
 
        Update l'attribut
        -------
             - sommet (dict) : dictionnaire {nom (str) : Sommet} avec ce nouveau sommet
        """
        if type(nom) != str:
            nom = str(nom)
        if nom not in self.sommet:
            self.sommet[nom] = Sommet(nom)
        return self.sommet[nom]
 
    def ajouter_arc(self, source, destination, poids):
        """
        Ajoute un arc orienté pondéré.
 
        Cas limites:
            - Les sommets sont créés s'ils n'existent pas.
            - Si l'arc existe déjà, seul le plus petit poids est conservé.
 
        Parameters
        ----------
        source : str or Sommet
            Sommet de départ de l'arc (ou son nom).
        destination : str or Sommet
            Sommet d'arrivée de l'arc (ou son nom).
        poids : int or float
            Poids de l'arc, positif ou nul.
 
        Raises
        ------
        ValueError
            Si poids < 0.
 
        Returns
        -------
        None.
 
        Update les attributs
        -------
            - weight (dict) : dictionnaire {(nom_source, nom_dest) : poids}
            - sommet (dict) : dictionnaire {nom (str) : Sommet} si le sommet n'existe pas
 
        """
        if poids < 0:
            raise ValueError("L'algorithme Dijkstra exige des poids positifs ou nuls")
        # accepte un nom ou un Sommet
        s = self.ajouter_sommet(source.nom if isinstance(source, Sommet) else source)
        d = self.ajouter_sommet(destination.nom if isinstance(destination, Sommet) else destination)
        cle = (s.nom, d.nom)
        if cle in self.weight and poids >= self.weight[cle]:
            return
        self.weight[cle] = poids
 
    def changer_nom(self, nom):
        """
        Change le nom du graphe.
 
        Parameters
        ----------
        nom : str
            Nouveau nom. Converti en str s'il ne l'est pas.
 
        Returns
        -------
        None.
 
        Update l'attribut
        -------
            - nom (str) : nom du graphe.
 
        """
        self.nom = str(nom)
 
    def initialiser_avec_dict(self, donnee):
        """
        Remplit le graphe à partir d'un dictionnaire.
 
        Parameters
        ----------
        donnee : dict
            Dictionnaire de la forme
            {"nom": str, "sommets": [str, ...], "arcs": [[source, dest, poids], ...]}.
 
        Raises
        ------
        KeyError
            Si une des clés "nom", "sommets" ou "arcs" est absente.
 
        Returns
        -------
        None.
 
        Update les attributs
        -------
            - weight (dict) : dictionnaire {(nom_source, nom_dest) : poids}
            - sommet (dict) : dictionnaire {nom (str) : Sommet}
            - nom (str) : nom du graphe.
 
        """
        self.changer_nom(donnee["nom"])
        for s in donnee["sommets"]:
            self.ajouter_sommet(s)
        for s, d, p in donnee["arcs"]:
            self.ajouter_arc(s, d, p)
 
    def initialiser_avec_fichier(self, nom_fichier):
        """
        Remplit le graphe à partir d'un fichier JSON.
 
        Parameters
        ----------
        nom_fichier : str
            Chemin du fichier JSON. Son contenu doit avoir le format attendu
            par initialiser_avec_dict.
 
        Returns
        -------
        None.
 
        Update (via initialiser_avec_dict) les attributs:
        -------
            - weight, sommet, nom.
 
        """
        f =open(str(nom_fichier), "r", encoding="utf-8") 
        self.initialiser_avec_dict(json.load(f))
        f.close()
 
    def sauver_dans_fichier(self, nom_fichier):
        """
        Sauvegarde le graphe dans un fichier JSON, au format lu par
        initialiser_avec_fichier.
 
        Parameters
        ----------
        nom_fichier : str
            Chemin du fichier à écrire (écrasé s'il existe).
 
        Returns
        -------
        None.
 
        """
        donnee = {
            "nom": self.nom,
            "sommets": list(self.sommet),
            "arcs": [[s, d, p] for (s, d), p in self.weight.items()],
        }
        f = open(nom_fichier, mode="w", encoding="utf_8")
        f.write(json.dumps(donnee))
        f.close()
        
 
    def dijkstra(self, depart):
        """
        Algorithme de Dijkstra : plus courts chemins depuis un sommet.
 
        Parameters
        ----------
        depart : str or Sommet
            Sommet de départ (ou son nom).
 
        Raises
        ------
        ValueError
            Si le sommet de départ n'appartient pas au graphe.
 
        Returns
        -------
        P : Graphe
            Arborescence des plus courts chemins, nommée "P_<depart>",
            contenant tous les sommets du graphe et les arcs utilisés par
            les plus courts chemins.
            Deux attributs sont ajoutés :
            - P.distance (dict) : {sommet : distance minimale depuis depart},
              float("inf") si le sommet est inatteignable ;
            - P.pred (dict) : {sommet : prédécesseur sur un plus court
              chemin} (absent pour depart et les sommets inatteignables).
 
        """
        # accepte un nom ou un Sommet
        if isinstance(depart, Sommet):
            depart = depart.nom
        if depart not in self.sommet:
            raise ValueError(f"Sommet de départ inconnu : {depart}")
 
        # Listes d'adjacence construites une seule fois : O(A)
        voisins = {s: [] for s in self.sommet}
        for (a, b), w in self.weight.items():
            voisins[a].append((b, w))
 
        inf = float("inf")
        d = {s: inf for s in self.sommet}
        d[depart] = 0
        pred = {}  # prédécesseur de chaque sommet
        dans_P = set()  # sommets dont la distance est définitive
 
        while True:
            # Sommet hors de P de distance minimale
            u = None
            for s in self.sommet:
                if s not in dans_P and d[s] < inf and (u is None or d[s] < d[u]): # Recherche le sommet suivant a explorer de plus petite distance d[s]
                    u = s
            if u is None:  # plus aucun sommet atteignable
                break
 
                
            dans_P.add(u) # Mettre u dans dans_P, l'ensemble des noeuds visiter
 
            for v, w in voisins[u]: # explore les voisins de u (sommet,poids)
                if v not in dans_P and d[u] + w < d[v]:
                    d[v] = d[u] + w # Mise à jour de la distance des voisins de u
                    pred[v] = u # u est le point du chemin pour aller vers v, les voisins de u non exploré
 
        # Construction de l'arborescence des plus courts chemins
        P = Graphe(f"P_{depart}")
        for s in self.sommet:
            P.ajouter_sommet(s)
        for b, a in pred.items():
            P.ajouter_arc(a, b, self.weight[(a, b)])
        P.distance = d
        P.pred = pred
        return P
 
    @staticmethod
    def chemin(pred, depart, arrive):
        """
        Reconstruit un chemin à partir du dictionnaire des prédécesseurs
        renvoyé par dijkstra.
 
        Parameters
        ----------
        pred : dict
            Dictionnaire {sommet : prédécesseur sur un plus court chemin}.
        depart : str
            Nom du sommet de départ (celui utilisé pour calculer pred).
        arrive : str
            Nom du sommet d'arrivée. Doit être atteignable depuis depart.
 
        Returns
        -------
        list of str
            Sommets du chemin dans l'ordre, de depart vers arrive.
 
        Raises
        ------
        KeyError
            Si arrive n'est pas atteignable depuis depart.
 
        """
        var = [arrive]
        while var[-1] != depart: # il aurait été possible de faire cela avec dict_solution fournit par djikstra  pour ne recherché que les sommets atteignables depuis depart
            var.append(pred[var[-1]])
        return var[::-1]
 
    def _analyse(self):  
        """
        Calcule les distances minimales entre tous les couples de sommets.
        Permet de simplifier les 2 fonctions rapport_textuel et rapport_html, un calcul identique étant nécessaire pour les deux.
        
        L'objectif de cette fonction est une utilisation en interne.
        Returns
        -------
        tuple
            (dict_solution, tableau, maxi, couples) 
            où dict_solution est (dict):
                - {sommet : résultat de dijkstra}
                
            tableau est (dict):
                - {a : {b : distance minimale entre a et b via dict_solution[a][b]}}
                
            maxi (int):
                - la plus grande distance finie
            couples :
                - la liste des couples (a, b) qui la réalisent ,.
        """
        inf = float("inf")
        dict_solution = {a: self.dijkstra(a) for a in self.sommet}
        tableau = {a: dict_solution[a].distance for a in self.sommet}
        maxi, couples = 0, []
        
        for a in tableau:
            for b in dict_solution[a].pred:  # sommets atteignables depuis a (a exclu), dans l'ordre de découverte de Dijkstra
                d = tableau[a][b]
                if d > maxi:
                    maxi, couples = d, [(a, b)]
                elif d == maxi:
                    couples.append((a, b))
        return dict_solution, tableau, maxi, couples
 
    def _svg(self, pred=None, depart=None, arrive=None):
        """
        Renvoie l'image SVG du graphe, sous forme de texte.
 
        dot.pipe lance la commande dot de Graphviz et renvoie le SVG en str,
        qui s'insère tel quel dans la page HTML (print(dot) n'afficherait
        que la source DOT, pas le dessin).
        
        L'objectif de cette fonction est une utilisation en interne.

        Utilisation de la bibliothèque graphviz: https://graphviz.readthedocs.io/en/stable/manual.html
 
        Parameters
        ----------
        pred : dict, optional
            Dictionnaire des prédécesseurs renvoyé par dijkstra.
        depart, arrive : str, optional
            Extrémités du plus court chemin à colorer en rouge.
            Si pred est None, aucun chemin n'est coloré.
 
        Returns
        -------
        str
            Image SVG à insérer directement dans le HTML.
        """
        if pred is None:
            sommets_rouges, arcs_rouges = set(), set()
        else:
            sommets_rouges = set(Graphe.chemin(pred, depart, arrive)) # construit l'ensemble des sommets du chemins entre depart et arrivé grace à la fonction statique chemin
            arcs_rouges = {(pred[v], v) for v in sommets_rouges if v != depart} # Construit un set de tuples 
 
        dot = graphviz.Digraph(self.nom) # Construit un objet graph graphviz.Digraph:  Directed graph source code in the DOT language.
 
        
        for s in self.sommet:
            couleur ="red" if s in sommets_rouges else "black" #paramétrise la couleur du sommet
            dot.node(s, color=couleur)
            # node(name, label=None, _attributes=None, **attrs)
            # Create a node.
            #attrs – Any additional node attributes (must be strings), ici color
            
        for (s, d), p in self.weight.items():
            couleur = "red" if (s, d) in arcs_rouges else "black" #paramétrise la couleur de l'arc
            dot.edge(s, d, label=str(p), color=couleur, fontcolor=couleur)
            # edge(tail_name, head_name, label=None, _attributes=None, **attrs)
            # Create an edge between two nodes.

            
        return dot.pipe(format="svg", encoding="utf-8") 
        # pipe(format=None, renderer=None, formatter=None, neato_no_op=None, quiet=False, *, engine=None, encoding=None)
        # Return the source piped through the Graphviz layout command. 
        # format (Optional[str]) – The output format used for rendering ('pdf', 'png', etc.)
        # Ainsi, le graphe est renvoyé sous format svg brut
 
        
    def _png(self, pred=None, depart=None, arrive=None, nom_fichier=None):
        """
        Crée l'image PNG du graphe avec dot et renvoie la balise <img> correspondante.
 
        Écrit d'abord la source DOT avec _dot, puis lance la commande
        système dot -Tpng 
        Variante de _svg qui passe par un fichier au lieu de pipe : le
        fichier .gv est ensuite converti en image PNG par _png.

        L'objectif de cette fonction est une utilisation en interne.
        
        Utilisation de la bibliothèque graphviz: https://graphviz.readthedocs.io/en/stable/manual.html
        Parameters
        ----------
        pred : dict, optional
            Dictionnaire des prédécesseurs renvoyé par dijkstra.
        depart, arrive : str, optional
            Extrémités du plus court chemin à colorer en rouge.
            Si pred est None, aucun chemin n'est coloré.
        nom_fichier : str, optional
            Nom des fichiers, sans extension. Par défaut le nom du graphe.
 
        Returns
        -------
        str
            Balise HTML <img src="nom_fichier.png" alt="graphe">.
 
        Écrit les fichiers
        -------
            - nom_fichier.gv et nom_fichier.png (écrasés s'ils existent).
        """
        
        if nom_fichier is None:
            nom_fichier = self.nom
 
        if pred is None:
            sommets_rouges, arcs_rouges = set(), set()
        else:
            sommets_rouges = set(Graphe.chemin(pred, depart, arrive)) # construit l'ensemble des sommets du chemins entre depart et arrivé
            arcs_rouges = {(pred[v], v) for v in sommets_rouges if v != depart} # Construit un set de tuples 
        
            
        dot = graphviz.Digraph(self.nom,filename=f"{nom_fichier}.gv",format="svg") # Construit un objet graph graphviz.Digraph:  Directed graph source code in the DOT language.
 
        
        for s in self.sommet:
            couleur ="red" if s in sommets_rouges else "black" #paramétrise la couleur du sommet
            dot.node(s, color=couleur)
            # node(name, label=None, _attributes=None, **attrs)
            # Create a node.
            #attrs – Any additional node attributes (must be strings), ici color
            
        for (s, d), p in self.weight.items():
            couleur = "red" if (s, d) in arcs_rouges else "black"
            dot.edge(s, d, label=str(p), color=couleur, fontcolor=couleur)
            # edge(tail_name, head_name, label=None, _attributes=None, **attrs)
            # Create an edge between two nodes.
        dot.save()  #Save the DOT source to file. Ensure the file ends with a newline.
        
        fichier_gv = f"{nom_fichier}.gv"  
        fichier_png = f"{nom_fichier}.png"
        
        graphviz.render("dot", format="png", filepath=fichier_gv, outfile=fichier_png)
        # Save the source to file and render with the Graphviz engine.
        #Returns:  (possibly relative) path of the rendered file.

        return f'<img src="{html.escape(fichier_png)}" alt="graphe">'
 
    def rapport_textuel(self):
        """
        Construit un rapport texte décrivant le graphe.
 
        Le rapport contient : le nom, la liste des sommets, la liste des
        arcs, le tableau des distances minimales entre tous les couples de
        sommets (Dijkstra depuis chaque sommet), la plus grande de ces
        distances et un plus court chemin pour chaque couple qui la réalise.
 
        Exemple:
            Rapport sur le graphe 'graphe043'
 
            - 4 sommets : A, B, C, D
            - 9 arcs : (D, C, 8), (D, B, 6), (B, D, 6), (A, C, 3), (A, B, 2), (A, D, 7), (C, A, 7), (C, B, 9), (D, A, 8)
 
            Tableau des distances minimales entre les sommets
 
               A  B  C  D
            A  0  2  3  7
            B 14  0 14  6
            C  7  9  0 14
            D  8  6  8  0
 
            La plus grande longueur des plus courts chemins est 14
 
            - chemin 1 : B -> D -> C
            - chemin 2 : B -> D -> A
            - chemin 3 : C -> A -> D
 
        Returns
        -------
        str
            Le rapport, sur plusieurs lignes.
 
        """
        inf = float("inf")
        dict_solution, tableau, maxi, couples = self._analyse()
 
        sommets = ", ".join(self.sommet)
        arcs = ", ".join(f"({s}, {d}, {p})" for (s, d), p in self.weight.items())
 
        # largeur de la colonne des noms et largeur des autres colonnes
        
        larg_nom = max((len(s) for s in self.sommet), default=0)
        larg = max( [len(str(maxi))] + [larg_nom] )
        
        entete = " " * larg_nom + "".join(f" {b:>{larg}}" for b in tableau) # >{larg} aligne à droite et complete à gauche dans un espace totale de taille larg
        lignes = []
        for a in tableau:
            ligne = f"{a:<{larg_nom}}"
            for b in tableau:
                n = tableau[a][b]
                ligne += f" {'-' if n == inf else n:>{larg}}"
            lignes.append(ligne)
        lignes = "\n".join(lignes)
 
        chemins = "\n".join(f"- chemin {i} : " + " -> ".join(Graphe.chemin(dict_solution[a].pred, a, b)) for i, (a, b) in enumerate(couples, 1))
        # Enumerate créer la liste [i, couples[i] for i in range(len(couples))]
 
        return (
            f"Rapport sur le graphe '{self.nom}'\n"
            "\n"
            f"- {len(self.sommet)} sommets : {sommets}\n"
            f"- {len(self.weight)} arcs : {arcs}\n"
            "\n"
            "Tableau des distances minimales entre les sommets\n"
            "\n"
            f"{entete}\n"
            f"{lignes}\n"
            "\n"
            f"La plus grande longueur des plus courts chemins est {maxi}\n"
            "\n"
            f"{chemins}"
        )
    def rapport_html(self):
        """
 
        Affiche le rapport HTML du graphe dans le notebook, avec des
        images PNG.
 
        Raccourci pour rapport_html_enrichie(type_methode='png').
 
        Returns
        -------
        None.
 
        """
        return self.rapport_html_enrichie()
 
    def rapport_html_enrichie(self,type_methode='svg'):
        """
        Construit et affiche un rapport HTML décrivant le graphe :
        description, dessin, tableau des distances minimales, plus grande
        longueur des plus courts chemins et dessin de chacun de ces chemins
        en rouge.
 
        Parameters
        ----------
        type_methode : str, optional
            Format des images :
            - 'png' (par défaut) : fichiers PNG créés par _png ;
            - 'svg' : SVG intégré directement à la page par _svg.
            Toute autre valeur ne produit aucune image.
 
        Returns
        -------
        str
            Le rapport HTML, sur plusieurs lignes.
            La page est affichée dans le notebook par
            IPython.display.display ; elle n'est pas renvoyée.
        
        Par défaut, n'écris pas de fichier
        Écrit les fichiers (si type_methode == 'png')
        -------
            - nom.gv et nom.png pour le graphe entier ;
            - nom_i.gv et nom_i.png pour le i-ème chemin.
        """
        
        e = html.escape
        inf = float("inf")
        dict_solution, tableau, maxi, couples = self._analyse()
 
        entete = "<tr><th></th>" + "".join(f"<th>{e(b)}</th>" for b in tableau) + "</tr>"
        lignes = ""
        for a in tableau:
            cellules = "".join(
                f"<td>{'-' if tableau[a][b] == inf else tableau[a][b]}</td>"
                for b in tableau
            )
            lignes += f"<tr><th>{e(a)}</th>{cellules}</tr>\n"
 
        arcs = ", ".join(f"({e(s)}, {e(d)}, {p})" for (s, d), p in self.weight.items())
 
        chemins = ""
        if type_methode == 'png':
        
        
        
 
            for i, (a, b) in enumerate(couples, 1):
                pred = dict_solution[a].pred
                texte = " -> ".join(Graphe.chemin(pred, a, b))
                
                chemins += f"<h3>Chemin {i} : {e(texte)}</h3>\n{self._png(pred, a, b,f"{self.nom}_{i}")}\n"
        elif type_methode=='svg':
            for i, (a, b) in enumerate(couples, 1):
                pred = dict_solution[a].pred
                texte = " -> ".join(Graphe.chemin(pred, a, b))
                chemins += f"<h3>Chemin {i} : {e(texte)}</h3>\n{self._svg(pred, a, b)}\n"
 
        page =f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Rapport sur le graphe {e(self.nom)}</title>
</head>
<body>
  <h1>Rapport sur le graphe '{e(self.nom)}'</h1>
 
  <h2>Description du graphe</h2>
  <ul>
    <li>{len(self.sommet)} sommets : {e(', '.join(self.sommet))}</li>
    <li>{len(self.weight)} arcs : {arcs}</li>
  </ul>
  {self._png() if type_methode == 'png' else self._svg() if type_methode == 'svg' else ''}
  
 
  <h2>Le plus court chemin de sommet à sommet</h2>
  <table>
    <caption>Distances minimales (ligne = départ, colonne = arrivée)</caption>
    {entete}
    {lignes}
  </table>
 
  <h2>Les plus courts chemins de plus grande longueur</h2>
  <p>La plus grande longueur des plus courts chemins entre 2 sommets est {maxi}.</p>
  {chemins}
 
</body>
</html>"""
        return page
 
    def __repr__(self):
        """
        Représentation du graphe.
 
        Returns
        -------
        str
            Chaîne de la forme "Graphe(n sommets, m arcs)".
 
        """
        return f"Graphe({len(self.sommet)} sommets, {len(self.weight)} arcs)"
 
    def __str__(self):
        """
        Représentation textuelle du graphe.
 
        Returns
        -------
        str
            Chaîne de la forme "<Graphe: nom, n sommets, m arcs>".
 
        """
        return f"<Graphe: {self.nom}, {len(self.sommet)} sommets, {len(self.weight)} arcs>"
 
 
class Sommet():
    """Sommet d'un Graphe.
 
    Attribut :
        nom (str) : nom du sommet.
 
    """
 
    def __init__(self, nom):
        """
        Crée un sommet.
 
        Parameters
        ----------
        nom : str
            Nom du sommet.
 
        Returns
        -------
        None.
 
        """
        self.nom = nom
 
    def __eq__(self, autre):
        """
        Deux sommets sont égaux s'ils ont le même nom.
 
        Parameters
        ----------
        autre : object
            Objet à comparer.
 
        Returns
        -------
        bool
            True si autre est un Sommet de même nom.
 
        """
        return isinstance(autre, Sommet) and self.nom == autre.nom
 
    def __hash__(self):
        """Hash pour __eq__ (permet de mettre un Sommet dans un set et permet de vérifier l'egalité entre 2 sommets).
        
        Exemple :  
        
        g1 = Graphe("g1")
        g1.ajouter_arc("A", "B", 2)

        g2 = Graphe("g2")
        g2.ajouter_arc("B", "C", 5)

        S1 = set(g1.sommet.values())
        S2 = set(g2.sommet.values())

        Permet de calculer S1 & S2 (intersection) et S1 | S2 (union) et S1 - S2 (difference)

        
        Returns
        -------
        int
            Hash du nom du sommet."""
        return hash(self.nom)
 
    def __repr__(self):
        """
        Représentation du sommet.
 
        Returns
        -------
        str
            Chaîne de la forme "Sommet(nom)".
 
        """
        return f"Sommet({self.nom})"
 
 
class Arc():
    """Arc orienté et pondéré d'un Graphe.
 
    Attributs :
        source (Sommet) : sommet de départ de l'arc.
        destination (Sommet) : sommet d'arrivée de l'arc.
        poids (int) : poids de l'arc, positif ou nul.
 
    """
 
    def __init__(self, source, destination, poids):
        """
        Crée un arc.
 
        Parameters
        ----------
        source : Sommet
            Sommet de départ.
        destination : Sommet
            Sommet d'arrivée.
        poids : int
            Poids de l'arc, positif ou nul.
 
        Returns
        -------
        None.
 
        """
        self.source = source
        self.destination = destination
        self.poids = poids
 
    def __repr__(self):
        """
        Représentation de l'arc.
 
        Returns
        -------
        str
            Chaîne de la forme "Arc('s' -> 'd', poids)".
 
        """
        return f"Arc({self.source.nom!r} -> {self.destination.nom!r}, {self.poids})"
 
    def __str__(self):
        """
        Représentation textuelle de l'arc.
 
        Returns
        -------
        str
            Chaîne de la forme "(source, destination, poids)".
 
        """
        return f"({self.source.nom}, {self.destination.nom}, {self.poids})"
 