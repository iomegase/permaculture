-- Compléments au schéma du tome 11 (database/schema.sql), qui n'est pas modifié.
CREATE TABLE taxon_info(taxon_id TEXT PRIMARY KEY REFERENCES taxon(id), name TEXT NOT NULL, status TEXT NOT NULL, family TEXT, genus TEXT, major_group TEXT);
CREATE INDEX taxon_info_family ON taxon_info(family);
CREATE INDEX taxon_info_genus ON taxon_info(genus);
CREATE TABLE vernacular_name(taxon_id TEXT NOT NULL REFERENCES taxon(id), name TEXT NOT NULL, language TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,name,language));
-- Résumé d'une ligne par plante, dérivé de measurement. NULL = indifférent (voir colonne) ou inconnu.
CREATE TABLE ecologie(taxon_id TEXT PRIMARY KEY REFERENCES taxon(id), lumiere REAL, temperature REAL, humidite REAL, reaction REAL, nutriments REAL, salinite REAL, indifferent TEXT NOT NULL, estime TEXT NOT NULL, agregat INTEGER NOT NULL CHECK(agregat IN (0,1)));
CREATE TABLE nom_non_rattache(source_id TEXT NOT NULL REFERENCES source(id), name TEXT NOT NULL, reason TEXT NOT NULL, proposition TEXT, PRIMARY KEY(source_id,name));
CREATE INDEX taxon_name_nocase ON taxon_name(name COLLATE NOCASE);
-- Espèces relevées par habitat européen (FloraVeg / EUNIS). frequence : % des relevés ; fidelite : coefficient phi x 100 ;
-- dominance : % des relevés où l'espèce couvre plus de 25 % du sol ou plus que toutes les autres. NULL = sous le seuil de publication.
CREATE TABLE habitat(code TEXT PRIMARY KEY, name TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE TABLE habitat_espece(habitat_code TEXT NOT NULL REFERENCES habitat(code), source_name TEXT NOT NULL, taxon_id TEXT NOT NULL REFERENCES taxon(id), agregat INTEGER NOT NULL CHECK(agregat IN (0,1)), frequence REAL, fidelite REAL, dominance REAL, PRIMARY KEY(habitat_code,source_name));
CREATE INDEX habitat_espece_taxon ON habitat_espece(taxon_id);

-- Effets mesurés d'une plante (acteur) sur une autre (cible). Une ligne par observation publiée.
-- sens : 1 favorable à la cible, -1 défavorable, 0 pas d'effet net. NULL : incertitude non publiée, sens non jugé.
CREATE TABLE effet(id INTEGER PRIMARY KEY, acteur_id TEXT NOT NULL REFERENCES taxon(id), cible_id TEXT NOT NULL REFERENCES taxon(id), type TEXT NOT NULL CHECK(type IN ('allelopathie','concurrence','culture_associee','sol','recrutement')), mesure TEXT NOT NULL, valeur REAL NOT NULL, sens INTEGER CHECK(sens IN (-1,0,1)), conditions TEXT NOT NULL CHECK(conditions IN ('laboratoire','serre','champ','non precise')), detail TEXT, reference TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX effet_acteur ON effet(acteur_id);
CREATE INDEX effet_cible ON effet(cible_id);
CREATE TABLE compagnonnage(taxon_id TEXT NOT NULL REFERENCES taxon(id), compagne_id TEXT NOT NULL REFERENCES taxon(id), source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,compagne_id,source_id)) WITHOUT ROWID;

-- Chimie
CREATE TABLE compose(id TEXT PRIMARY KEY, nom TEXT NOT NULL, classe TEXT, inchikey TEXT);
CREATE TABLE activite_compose(compose_id TEXT NOT NULL REFERENCES compose(id), activite TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(compose_id,activite)) WITHOUT ROWID;
CREATE INDEX activite_nom ON activite_compose(activite);
CREATE TABLE plante_compose(taxon_id TEXT NOT NULL REFERENCES taxon(id), compose_id TEXT NOT NULL REFERENCES compose(id), source_id TEXT NOT NULL REFERENCES source(id), partie TEXT NOT NULL, teneur_max_ppm REAL, PRIMARY KEY(taxon_id,compose_id,source_id,partie)) WITHOUT ROWID;
CREATE INDEX plante_compose_compose ON plante_compose(compose_id);

-- Insectes, animaux, champignons, bactéries, virus et plantes en relation avec la plante
CREATE TABLE relation_vivante(taxon_id TEXT NOT NULL REFERENCES taxon(id), categorie TEXT NOT NULL, organisme TEXT NOT NULL, groupe TEXT NOT NULL, ordre TEXT, famille TEXT, observations INTEGER NOT NULL, etudes INTEGER NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,categorie,organisme,source_id)) WITHOUT ROWID;
CREATE INDEX relation_organisme ON relation_vivante(organisme);
CREATE TABLE auxiliaire(proie TEXT NOT NULL, organisme TEXT NOT NULL, categorie TEXT NOT NULL, ordre TEXT, famille TEXT, observations INTEGER NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(proie,organisme,categorie)) WITHOUT ROWID;
CREATE INDEX auxiliaire_organisme ON auxiliaire(organisme);

-- Répartition (zones botaniques TDWG niveau 3) et statut envahissant
CREATE TABLE zone(code TEXT PRIMARY KEY, nom TEXT NOT NULL, continent TEXT NOT NULL);
CREATE TABLE repartition(taxon_id TEXT NOT NULL REFERENCES taxon(id), zone_code TEXT NOT NULL REFERENCES zone(code), introduite INTEGER NOT NULL, eteinte INTEGER NOT NULL, douteuse INTEGER NOT NULL, PRIMARY KEY(taxon_id,zone_code)) WITHOUT ROWID;
CREATE INDEX repartition_zone ON repartition(zone_code);
CREATE TABLE envahissante(taxon_id TEXT NOT NULL REFERENCES taxon(id), source_id TEXT NOT NULL REFERENCES source(id), statut TEXT NOT NULL, regions INTEGER NOT NULL, PRIMARY KEY(taxon_id,source_id,statut)) WITHOUT ROWID;
CREATE INDEX measurement_trait ON measurement(trait_id);
