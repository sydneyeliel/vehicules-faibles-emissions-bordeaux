import os
import json
import time
import requests
import pandas as pd


CACHE_PATH = 'sirene_cache.json'


def load_cache(path=CACHE_PATH):
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_cache(cache, path=CACHE_PATH):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def fetch_sirene_etablissements(siren):
    url = f'https://entreprise.data.gouv.fr/api/sirene/v3/etablissements?per_page=100&siren={siren}'
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        j = r.json()
        items = j.get('etablissements') or j.get('items') or []
        if not items:
            return None
        # take first establishment (may be main or one of multiple)
        e = items[0]
        return {
            'siren': siren,
            'code_commune': e.get('code_commune'),
            'code_postal': e.get('code_postal'),
            'libelle_commune': e.get('libelle_commune'),
            'adresse': ', '.join(filter(None, [e.get('numero_voie'), e.get('type_voie'), e.get('libelle_voie'), e.get('complement_adresse')] )) if isinstance(e, dict) else None,
        }
    except Exception:
        return None


def enrich_csv(input_csv='bordeaux_vehicules.csv', output_csv='bordeaux_vehicules_enriched.csv', limit=None, sleep=0.2):
    df = pd.read_csv(input_csv, encoding='utf-8', low_memory=False)
    cache = load_cache()

    siren_col = 'sirenDeclarant' if 'sirenDeclarant' in df.columns else (df.columns[0])
    sirens = pd.Series(df[siren_col].astype(str).unique())
    if limit:
        sirens = sirens.head(limit)

    updated = 0
    for siren in sirens:
        if siren in cache:
            continue
        info = fetch_sirene_etablissements(siren)
        cache[siren] = info
        updated += 1
        if updated % 50 == 0:
            save_cache(cache)
        time.sleep(sleep)

    save_cache(cache)

    # Map cache onto dataframe
    def lookup(s):
        return cache.get(str(s))

    info_df = df[siren_col].astype(str).apply(lambda s: lookup(s) or {})
    # normalize into columns
    info_norm = pd.json_normalize(info_df)
    info_norm.index = df.index
    out = pd.concat([df, info_norm], axis=1)
    out.to_csv(output_csv, index=False, encoding='utf-8')
    print(f'Enriched CSV written to {output_csv}')


if __name__ == '__main__':
    enrich_csv()
