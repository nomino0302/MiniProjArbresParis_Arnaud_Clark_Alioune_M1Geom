library(tidyverse)
library(gridExtra)
library(scales)

chemin <- "C:/Users/datur/Documents/projet/MiniProjArbresParis_Arnaud_Clark_Alioune_M1Geom/livrables/bilan_par_arrondissement.csv"
sortie <- "C:/Users/datur/Documents/projet/MiniProjArbresParis_Arnaud_Clark_Alioune_M1Geom/livrables/graphiques_R"
dir.create(sortie, showWarnings = FALSE, recursive = TRUE)

df <- read_csv(chemin, show_col_types = FALSE) %>%
  mutate(
    arr  = paste0(c_ar, ifelse(c_ar == 1, "er", "e")),
    zone = ifelse(c_ar <= 10, "Centre (1er-10e)", "Périphérie (11e-20e)")
  )

# Tableau des statistiques descriptives
vars <- c(
  "nb_arbres", "nb_essences_evaluees", "note_carbone_moyenne",
  "pct_arbres_adaptes_parmi_evalues", "pct_essences_adaptees_parmi_evaluees",
  "score_carbone_total", "taux_couverture_carbone"
)

stats <- df %>%
  select(all_of(vars)) %>%
  pivot_longer(everything(), names_to = "indicateur", values_to = "val") %>%
  group_by(indicateur) %>%
  summarise(
    moyenne    = round(mean(val), 2),
    ecart_type = round(sd(val), 2),
    min        = round(min(val), 2),
    mediane    = round(median(val), 2),
    max        = round(max(val), 2),
    .groups    = "drop"
  )

print(stats)
tab_png <- tableGrob(stats, rows = NULL)
grid.arrange(tab_png)
ggsave(file.path(sortie, "00_tableau_stats.png"), tab_png, width = 9.5, height = 3, dpi = 300, bg = "white")

# Répartition du patrimoine arboré par arrondissement
moy_arbres <- mean(df$nb_arbres)

g1 <- ggplot(df, aes(x = reorder(arr, nb_arbres), y = nb_arbres, fill = zone)) +
  geom_col(width = 0.75, alpha = 0.9) +
  geom_hline(yintercept = moy_arbres, linetype = "dashed", color = "#C0392B", linewidth = 0.8) +
  geom_text(aes(label = comma(nb_arbres, big.mark = " ")), hjust = -0.12, size = 3.2) +
  annotate(
    "text", x = 3.5, y = moy_arbres + 800,
    label = paste0("Moyenne : ", comma(round(moy_arbres), big.mark = " "), " arbres"),
    color = "#C0392B", fontface = "bold", hjust = 0, size = 3.5
  ) +
  coord_flip() +
  scale_y_continuous(labels = label_number(big.mark = " "), expand = expansion(mult = c(0, 0.14))) +
  scale_fill_manual(values = c("Centre (1er-10e)" = "#5DADE2", "Périphérie (11e-20e)" = "#1E8449")) +
  labs(
    title = "Répartition du patrimoine arboré par arrondissement à Paris",
    x = "Arrondissement", y = "Nombre total d'arbres", fill = "géographie",
    caption = "Source : ADEME, Data.gouv | Réalisation : Clark SAINT-LOUIS"
  ) +
  theme_minimal() +
  theme(legend.position = "bottom")

print(g1)
ggsave(file.path(sortie, "repartition_arbres_arrondissement.png"), g1, width = 9, height = 6.5, dpi = 300, bg = "white")

# Bilan divergent (arbres adaptés & non adaptés)
df_div <- df %>%
  select(arr, nb_arbres_adaptes, nb_arbres_non_adaptes) %>%
  mutate(nb_arbres_non_adaptes = -nb_arbres_non_adaptes) %>%
  pivot_longer(-arr, names_to = "statut", values_to = "nb") %>%
  mutate(statut = ifelse(statut == "nb_arbres_adaptes", "Adaptés (+)", "Non adaptés (-)"))

g3 <- ggplot(df_div, aes(x = reorder(arr, nb), y = nb, fill = statut)) +
  geom_col() +
  geom_hline(yintercept = 0, color = "black") +
  coord_flip() +
  scale_fill_manual(values = c("Adaptés (+)" = "#27AE60", "Non adaptés (-)" = "#E74C3C")) +
  labs(
    title = "Arbres adaptés comparativement non adaptés par arrondissement",
    x = "Arrondissement", y = "Nombre d'arbres", fill = "Impact"
  ) +
  theme_minimal()
print(g3)
ggsave(file.path(sortie, "bilan_divergent_positif_negatif.png"), g3, width = 9, height = 6, dpi = 300, bg = "white")

#note carbone moyenne vs adaptation climatique
g4 <- ggplot(df, aes(x = note_carbone_moyenne, y = pct_arbres_adaptes_parmi_evalues,
                     size = score_carbone_total, color = zone)) +
  geom_smooth(aes(group = 1), method = "lm", se = FALSE, color = "grey40", show.legend = FALSE) +
  geom_point(alpha = 0.8) +
  geom_text(aes(label = arr), size = 3, vjust = -0.8, show.legend = FALSE) +
  scale_color_manual(values = c("Centre (1er-10e)" = "#2E86C1", "Périphérie (11e-20e)" = "#1E8449")) +
  labs(
    title = "Regression linéaire de la note carbone moyenne par rapport taux d'arbres adaptés",
    x = "Note carbone moyenne", y = "Arbres adaptés (%)",
    size = "Score carbone total", color = "Zone"
  ) +
  theme_minimal()

print(g4)
ggsave(file.path(sortie, "paradoxe_carbone_adaptation.png"), g4, width = 9, height = 6, dpi = 300, bg = "white")

# Comparaison Centre vs Périphérie
df_facets <- df %>%
  select(
    zone, arr,
    `Nombre d'arbres` = nb_arbres,
    `Score carbone total` = score_carbone_total,
    `Note carbone moyenne` = note_carbone_moyenne,
    `% arbres adaptés` = pct_arbres_adaptes_parmi_evalues
  ) %>%
  pivot_longer(-c(zone, arr), names_to = "indicateur", values_to = "valeur")

g5 <- ggplot(df_facets, aes(x = zone, y = valeur, fill = zone)) +
  geom_boxplot(alpha = 0.65, outlier.shape = NA, width = 0.5) +
  geom_jitter(width = 0.12, size = 2.2, alpha = 0.85, color = "#1B2631") +
  facet_wrap(~ indicateur, scales = "free_y", ncol = 2) +
  scale_fill_manual(values = c("Centre (1er-10e)" = "#5DADE2", "Périphérie (11e-20e)" = "#27AE60")) +
  labs(
    title = "Contraste structurel entre Paris Centre et la Périphérie",
    subtitle = "Distribution des 4 indicateurs clés (boîtes à moustaches et valeurs par arrondissement)",
    x = NULL, y = "Valeur de l'indicateur",
    caption = "Chaque point correspond à un arrondissement (n = 10 par secteur)."
  ) +
  theme_minimal() +
  theme(legend.position = "none")

print(g5)
ggsave(file.path(sortie, "comparaison_centre_peripherie.png"), g5, width = 9.5, height = 7, dpi = 300, bg = "white")

#Histogrammes 
df_hist <- df %>%
  select(
    `Nombre d'arbres` = nb_arbres,
    `Score carbone total` = score_carbone_total,
    `Note carbone moyenne` = note_carbone_moyenne,
    `Arbres adaptés (%)` = pct_arbres_adaptes_parmi_evalues
  ) %>%
  pivot_longer(everything(), names_to = "indicateur", values_to = "valeur")

moyennes_hist <- df_hist %>%
  group_by(indicateur) %>%
  summarise(moy = mean(valeur), .groups = "drop")

g7 <- ggplot(df_hist, aes(x = valeur)) +
  geom_histogram(bins = 7, fill = "#2E86C1", color = "white", alpha = 0.85) +
  geom_vline(data = moyennes_hist, aes(xintercept = moy),
             color = "#C0392B", linetype = "dashed", linewidth = 0.8) +
  facet_wrap(~ indicateur, scales = "free", ncol = 2) +
  labs(
    title = "Distribution des indicateurs sur les 20 arrondissements",
    x = "Valeur de l'indicateur", y = "Nombre d'arrondissements"
  ) +
  theme_minimal()

print(g7)
ggsave(file.path(sortie, "histogrammes_distribution.png"), g7, width = 9.5, height = 6.5, dpi = 300, bg = "white")

cat(sortie)

