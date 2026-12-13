# Hauteurs de plantes de BIEN, résumées par espèce, méthode et étude (10 millions de mesures individuelles à l'origine).
# Usage : Rscript telecharger_bien.R <fichier.csv>. Nécessite le paquet R « BIEN ». N'écrase jamais un fichier existant.
suppressMessages(library(BIEN))
cible <- commandArgs(trailingOnly = TRUE)[1]
if (is.na(cible)) stop("Donnez le fichier à écrire.")
if (file.exists(cible)) { cat("Déjà présent :", cible, "\n"); quit() }
nombre <- "trait_value ~ '^[0-9]+([.][0-9]+)?$'"
valeur <- "CASE WHEN trait_value ~ '^[0-9]+([.][0-9]+)?$' THEN trait_value::numeric END"
x <- BIEN:::.BIEN_sql(paste(
  "SELECT scrubbed_species_binomial AS espece, trait_name AS caractere, unit AS unite, method AS methode, project_pi AS auteur, url_source AS adresse,",
  "count(*) AS n, percentile_cont(0.5) WITHIN GROUP (ORDER BY", valeur, ") AS mediane,",
  "percentile_cont(0.95) WITHIN GROUP (ORDER BY", valeur, ") AS p95, max(", valeur, ") AS maxi",
  "FROM agg_traits WHERE trait_name IN ('whole plant height', 'maximum whole plant height') AND scrubbed_species_binomial IS NOT NULL",
  "AND access = 'public' AND", nombre, "GROUP BY 1,2,3,4,5,6 ;"))
if (is.null(x) || !nrow(x)) stop("BIEN n'a rien renvoyé : réessayez plus tard.")
partiel <- paste0(cible, ".part")
write.csv(x, partiel, row.names = FALSE, na = "", fileEncoding = "UTF-8")
file.rename(partiel, cible)
cat(nrow(x), "lignes,", length(unique(x$espece)), "espèces\n")
