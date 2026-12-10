"""Fusionne les reponses brutes DataForSEO du 2026-12-10 en un tableau CSV.
Aucune valeur n'est inventee: champ vide = pas de donnee renvoyee par l'API."""
import csv, json, pathlib

raw = pathlib.Path(__file__).resolve().parents[2] / "data/seo/raw"
out = pathlib.Path(__file__).resolve().parents[2] / "data/seo/processed"
out.mkdir(parents=True, exist_ok=True)

ov = {i["keyword"]: i for i in json.load(open(raw / "2026-12-10_labs-keyword-overview_fr-FR.json", encoding="utf-8"))["items"]}
ads = {i["keyword"]: i for i in json.load(open(raw / "2026-12-10_google-ads-search-volume_fr-FR.json", encoding="utf-8"))["items"]}
kd = json.load(open(raw / "2026-12-10_labs-bulk-keyword-difficulty_fr-FR.json", encoding="utf-8"))["items"]
intent = json.load(open(raw / "2026-12-10_labs-search-intent_fr.json", encoding="utf-8"))["items"]

rows = []
for kw, label, prob in intent:
    o, a = ov.get(kw, {}), ads.get(kw, {})
    vol = o.get("search_volume", a.get("search_volume"))
    rows.append({
        "mot_cle": kw,
        "volume_mensuel_fr": vol if vol is not None else "",
        "cpc_eur": o.get("cpc") if o.get("cpc") is not None else a.get("cpc", ""),
        "difficulte": kd.get(kw, o.get("keyword_difficulty", "")) if kd.get(kw, o.get("keyword_difficulty")) is not None else "",
        "intention": label,
        "probabilite_intention": prob,
        "langue_detectee": o.get("detected_language", ""),
        "donnee_volume_disponible": "oui" if vol is not None else "non",
        "date_releve": "2026-12-10",
    })
rows.sort(key=lambda r: (r["volume_mensuel_fr"] == "", -(r["volume_mensuel_fr"] or 0)))
with open(out / "2026-12-10_mots-cles_passe1.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(len(rows), "lignes ecrites;", sum(r["donnee_volume_disponible"] == "oui" for r in rows), "avec volume")
