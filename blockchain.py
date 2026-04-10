# ============================================================
#  blockchain.py  –  Moteur MedChain
# ============================================================

import hashlib
import json
import datetime
import os

FICHIER_CHAINE = "medchain_data.json"

# ----------------------------------------------------------
#  PERSISTANCE
# ----------------------------------------------------------
def _sauvegarder(chaine):
    with open(FICHIER_CHAINE, "w", encoding="utf-8") as f:
        json.dump(chaine, f, ensure_ascii=False, indent=2)

def _charger():
    if os.path.exists(FICHIER_CHAINE):
        with open(FICHIER_CHAINE, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def _get_chaine():
    chaine = _charger()
    if chaine is None:
        bloc_genese = _creer_bloc_genese()
        chaine = [bloc_genese]
        _sauvegarder(chaine)
    return chaine

# ----------------------------------------------------------
#  CORE
# ----------------------------------------------------------
def calculer_hash(index, horodatage, donnees, hash_precedent):
    contenu = json.dumps({
        "index": index,
        "horodatage": horodatage,
        "donnees": donnees,
        "hash_precedent": hash_precedent
    }, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(contenu.encode("utf-8")).hexdigest()

def _creer_bloc_genese():
    horodatage = str(datetime.datetime.now())
    donnees = {"message": "Bloc Genèse MedChain — Dossiers Médicaux Sécurisés"}
    h = calculer_hash(0, horodatage, donnees, "0" * 64)
    return {
        "index": 0,
        "horodatage": horodatage,
        "donnees": donnees,
        "hash_precedent": "0" * 64,
        "hash": h,
    }

# ----------------------------------------------------------
#  API PUBLIQUE
# ----------------------------------------------------------
def ajouter_dossier(nom, date_naissance, groupe_sanguin,
                    medecin, diagnostic, traitement, notes=""):
    chaine = _get_chaine()
    hash_prec = chaine[-1]["hash"]
    horodatage = str(datetime.datetime.now())
    donnees = {
        "nom": nom,
        "date_naissance": date_naissance,
        "groupe_sanguin": groupe_sanguin,
        "medecin": medecin,
        "diagnostic": diagnostic,
        "traitement": traitement,
        "notes": notes,
    }
    index = len(chaine)
    h = calculer_hash(index, horodatage, donnees, hash_prec)
    bloc = {
        "index": index,
        "horodatage": horodatage,
        "donnees": donnees,
        "hash_precedent": hash_prec,
        "hash": h,
    }
    chaine.append(bloc)
    _sauvegarder(chaine)
    return bloc


def verifier_dossier(hash_recherche):
    chaine = _get_chaine()
    for bloc in chaine:
        if bloc["hash"] == hash_recherche:
            return bloc
    return None


def obtenir_dossiers():
    chaine = _get_chaine()
    return [b for b in chaine if b["index"] != 0]


def obtenir_chaine_complete():
    return _get_chaine()


def verifier_chaine():
    chaine = _get_chaine()
    for i in range(1, len(chaine)):
        bloc = chaine[i]
        precedent = chaine[i - 1]
        h_recalc = calculer_hash(
            bloc["index"], bloc["horodatage"],
            bloc["donnees"], bloc["hash_precedent"]
        )
        if h_recalc != bloc["hash"]:
            return False, f"Hash invalide au bloc #{bloc['index']}"
        if bloc["hash_precedent"] != precedent["hash"]:
            return False, f"Lien brisé entre bloc #{i-1} et #{i}"
    return True, "Chaîne intègre — aucune altération détectée"


def detecter_falsification(index_bloc, donnees_modifiees):
    chaine = _get_chaine()
    bloc_ref = next((b for b in chaine if b["index"] == index_bloc), None)
    if bloc_ref is None:
        return None
    d_orig = bloc_ref["donnees"]
    hash_original = bloc_ref["hash"]
    hash_falsifie = calculer_hash(
        bloc_ref["index"], bloc_ref["horodatage"],
        donnees_modifiees, bloc_ref["hash_precedent"]
    )
    champs_modifies = []
    for cle in d_orig:
        if d_orig.get(cle) != donnees_modifiees.get(cle):
            champs_modifies.append({
                "champ": cle,
                "original": d_orig.get(cle, "—"),
                "falsifie": donnees_modifiees.get(cle, "—"),
            })
    return {
        "falsifie": hash_original != hash_falsifie,
        "champs_modifies": champs_modifies,
        "hash_original": hash_original,
        "hash_falsifie": hash_falsifie,
    }


def reinitialiser_chaine():
    if os.path.exists(FICHIER_CHAINE):
        os.remove(FICHIER_CHAINE)
    _get_chaine()
