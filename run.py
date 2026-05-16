import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gui.accueil import FenetreAccueil
app=FenetreAccueil()
app.mainloop()