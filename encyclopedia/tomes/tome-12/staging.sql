-- PostgreSQL, proposition non exécutée sur une base réelle.
CREATE TABLE IF NOT EXISTS botanical_catalogue_staging (
  id text PRIMARY KEY,
  scientific_name text NOT NULL,
  kingdom text NOT NULL CHECK (kingdom IN ('Plantae','Fungi')),
  payload jsonb NOT NULL,
  engine_eligible boolean NOT NULL DEFAULT false CHECK (NOT engine_eligible),
  review_status text NOT NULL DEFAULT 'candidate_editorial',
  imported_at timestamptz NOT NULL DEFAULT now(),
  CHECK (payload->>'id'=id),
  CHECK (payload->>'engine_eligible'='false')
);
-- Import via transaction et requêtes paramétrées. Pas de publication automatique.
