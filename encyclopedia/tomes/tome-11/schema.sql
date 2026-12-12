-- Prototype relationnel SQLite 3. Pas une migration PostgreSQL/Prisma.
PRAGMA foreign_keys=ON;
CREATE TABLE source(id TEXT PRIMARY KEY, title TEXT NOT NULL, url TEXT, license TEXT, version TEXT, retrieved_at TEXT);
CREATE TABLE taxon(id TEXT PRIMARY KEY, rank TEXT NOT NULL, parent_id TEXT REFERENCES taxon(id), synthetic INTEGER NOT NULL CHECK(synthetic IN (0,1)));
CREATE TABLE taxon_name(id TEXT PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), name TEXT NOT NULL, authority TEXT, status TEXT NOT NULL CHECK(status IN ('accepted','synonym','unresolved')), source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX taxon_name_lookup ON taxon_name(name);
CREATE TABLE external_identifier(taxon_id TEXT NOT NULL REFERENCES taxon(id), authority TEXT NOT NULL, external_id TEXT NOT NULL, version TEXT NOT NULL, PRIMARY KEY(authority,external_id,version));
CREATE TABLE cultivar(id TEXT PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), name TEXT NOT NULL, rootstock TEXT);
CREATE TABLE trait_definition(id TEXT PRIMARY KEY, label TEXT NOT NULL, unit TEXT, definition TEXT NOT NULL);
CREATE TABLE context(id TEXT PRIMARY KEY, description TEXT NOT NULL, protocol TEXT, observation_date TEXT);
CREATE TABLE measurement(id TEXT PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), trait_id TEXT NOT NULL REFERENCES trait_definition(id), source_id TEXT NOT NULL REFERENCES source(id), context_id TEXT REFERENCES context(id), raw_value TEXT NOT NULL, value_low REAL, value_high REAL, unit TEXT, status TEXT NOT NULL CHECK(status IN ('measured','derived','hypothetical','unknown')), CHECK(value_low IS NULL OR value_high IS NULL OR value_low<=value_high));
CREATE INDEX measurement_lookup ON measurement(taxon_id,trait_id);
CREATE TABLE interaction(id TEXT PRIMARY KEY, subject_id TEXT NOT NULL REFERENCES taxon(id), object_id TEXT NOT NULL REFERENCES taxon(id), mechanism TEXT NOT NULL, endpoint TEXT NOT NULL, sign TEXT NOT NULL CHECK(sign IN ('+','-','0','unknown')), evidence TEXT NOT NULL CHECK(evidence IN ('A','B','C','D','unknown')), source_id TEXT NOT NULL REFERENCES source(id), context_id TEXT REFERENCES context(id), publication_status TEXT NOT NULL CHECK(publication_status IN ('draft','reviewed','published','withdrawn')));
CREATE INDEX interaction_pair ON interaction(subject_id,object_id);
CREATE TABLE simulation(id TEXT PRIMARY KEY, reference_version TEXT NOT NULL, engine_version TEXT NOT NULL, scenario_hash TEXT NOT NULL, input_json TEXT NOT NULL, result_json TEXT NOT NULL);
