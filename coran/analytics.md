# Suivi des statistiques — compte TikTok Coran (@lem7710)

Mis à jour chaque jour par la tâche automatique.

## 2027-01-02 — point quotidien
- Metricool : c0294 Al-Hadid 20-21 « La vie d'ici-bas » (1 min 18, engrenages, fond nuit) programmée aujourd'hui 10:00 (10 h = 852, 18 h = 709), id 498939860. Vérifiée. Janvier : 2/20 (cible du jour 2).
- Vidéos manuelles pour Yanis : c0295 Al-Baqara 261-263 « L'aumône » (1 min 01, spirale, 13:00) et c0298 Al-Ankabut 2-7 « L'épreuve » (1 min 04, engrenages, 20:00). Vérifiées.
- Vidéos écartées (marquées "a_valider" dans queue.json) : c0292 Ibrahim 7-9 (verset 9 ajouté hors sujet), c0293 Al-Imran 26-28 (verset 28 ajouté hors sujet), c0297 Az-Zalzala (la vidéo enchaîne Al-Adiyat mais la mention dit « Az-Zalzala (1–11) » : mention fausse). c0296 Al-Baqara 214-216 gardée en réserve (le verset 215 du milieu parle des dépenses, un peu hors sujet).
- Leçon : les passages d'1 ou 2 versets allongés automatiquement à 1 min sortent souvent du sujet, et les petites sourates enchaînées donnent une mention fausse. Les 6 nouvelles vidéos lancées (c0299-c0304) sont des passages qui durent ~1 min à 1 min 40 d'eux-mêmes : Al-A'la 1-19, Al-Baqara 183-186, Ya-Sin 1-12, Al-Ghashiya 1-26, Al-Buruj 1-22, Al-Inshiqaq 1-25. À corriger plus tard dans generate.py : mention en bas quand deux sourates sont enchaînées.
- Stats : Metricool toujours arrêté au 30/12 (retard de synchronisation, pas un blocage). Al-Ahqaf 15-17 (1/01) pas encore visible ; statut Metricool « publiée ». Abonnés : 63 (30/12).
- Tests nouveau visuel / modèles d'animation : pas encore assez de données (aucune vidéo à partir de c0281 dans les stats).

## 2027-01-01 — point quotidien
- Metricool : c0288 Al-Ahqaf 15-17 « Envers ses parents » (1 min 21, billes) programmée aujourd'hui 10:00 (10 h = 1379, 18 h = 1222), id 497305487. Vérifiée. Janvier : 1/20 (cible du jour 1).
- Vidéos manuelles pour Yanis : c0290 Ar-Rahman 26-34 « Tout disparaîtra » (1 min 04, engrenages, 13:00) et c0291 Al-A'raf 23-27 « Le repentir d'Adam » (1 min 23, spirale, 20:00 ; le verset 27 ajouté met en garde les enfants d'Adam contre le Diable : reste dans le sujet). Vérifiées.
- Stats enfin rafraîchies (jusqu'au 30/12) : Al-Imran 195 (27/12) 709 vues, 9,2 % de j'aime ; An-Nahl 97-98 (28/12) 699 vues, 18,2 % ; Al-Imran 35-37 (30/12 10:00) 240 vues (moins d'1 jour). Les 3 vidéos Metricool de fin décembre sont « publiées », aucune erreur.
- Vidéos postées par Yanis avec ses propres légendes : « #islam » (26/12, 24 s ≈ c0258) 725 vues ; « #islam #sourates #mecca » (26/12 soir, 96 s ≈ c0244 Al-Kahf 1-10) 755 vues ; « Al hamdulilah #mekkah » (28/12, 21 s) 732 vues ; « La mère de maryam » (30/12 soir, 73 s) 706 vues en moins d'1 jour. Les autres manuelles (c0246, c0261, c0250, c0251, c0253, c0254, c0255, c0273, c0287, c0289) : pas encore vues dans les stats (Metricool s'arrête au 30/12), à revoir.
- Abonnés : 63 (30/12, +6 depuis le 25/12).
- Constat prudent : les vidéos de fin décembre tournent toutes autour de 700 vues, courtes ou ~1 min. Nouveau visuel satisfaisant (à partir de c0281) : aucune vidéo encore dans les stats → pas encore assez de données. Aucun changement de generate.py / satisfy.py.
- Stock : 7 vidéos prêtes (c0292-c0298), 39 passages libres → pas de génération.

## 2026-12-31 — point quotidien
- Metricool : pas de publication aujourd'hui (décembre 20/20, quota atteint). Les 20 vidéos de décembre sont « publiées », aucune erreur. Reprise le 1er janvier.
- Vidéos manuelles pour Yanis (nouveau visuel 30-12) : c0287 Maryam 2-9 « L'invocation de Zakariya » (1 min 08, spirale, 13:00) et c0289 Ghafir 60-64 « Invoquez-Moi » (1 min 15, sablier, 20:00). Vérifiées (animation, texte lisible, mention en bas, son dès le début, fin dans le sujet).
- c0288 Al-Ahqaf 15-17 (1 min 21, billes) vérifiée aussi, gardée pour plus tard (le verset 17 ajouté parle du fils ingrat envers ses parents : reste dans le sujet).
- Stats : Metricool toujours pas rafraîchi depuis le 26/12 (5 jours) → retard de synchronisation, pas un blocage. Al-Imran 195, An-Nahl 97-98, Al-Imran 35-37 et les manuelles depuis le 26/12 au soir absentes. Abonnés : 57 (25/12).
- File : 4 vidéos prêtes → 6 lancées (c0293-c0298), à vérifier demain (passages courts allongés à 1 min : vérifier que la fin reste dans le sujet).
- Tests nouveau visuel / modèles d'animation : pas encore assez de données.

## 2026-12-30 (soir) — nouveau visuel « satisfaisant » (demande de Yanis)
- Yanis a envoyé une vidéo d'un compte Coran avec des jeux de billes en fond. On ne reprend pas ses images : animations physiques originales fabriquées par coran/satisfy.py.
- Mise en page : cercle d'animation en haut, titre au-dessus, arabe + traduction Hamidullah dessous, mention en bas. Traduction un peu plus petite qu'avant (place prise par le cercle).
- 4 modèles à tour de rôle (jamais deux pareils de suite) : barre qui écrase les boules (1 boule au départ, une nouvelle naît à chaque boule écrasée), sablier (couches de couleurs, il se retourne), engrenages (petites boules couleur sable), spirale (boules qui naissent au centre).
- Toutes les vidéos durent au moins 1 minute (fin des courtes de 20-45 s). Si un passage est trop court, les versets suivants sont ajoutés : choisir de préférence des passages qui font 1 min d'eux-mêmes (sinon le verset ajouté peut changer de sujet, ex. Al-Imran 187).
- Aperçus validés par Yanis : c9104-c9109 (release « apercu »). Anciennes vidéos prêtes non publiées (c0262-c0280) passées en ancien_style, plus utilisées ; 6 nouvelles lancées (c0281-c0286).
- Test à suivre à partir du ~8/01 : nouveau visuel satisfaisant vs anciens (vues, % de j'aime, partages).

## 2026-12-30 — point quotidien
- Metricool : c0271 Al-Imran 35-37 « La mère de Maryam » (~1 min, 1 min 13, fond doré) programmée aujourd'hui 10:00 (10 h = 1432, 18 h = 1386), id 493532594. Vérifiée. Décembre : 20/20 (cible du jour 20) → plus aucune publication Metricool jusqu'au 1er janvier.
- Vidéos manuelles pour Yanis : c0255 Al-Imran 8-9 « Un cœur ferme » (courte, 24 s, 13:00) et c0273 Ar-Rum 20-25 « Parmi Ses signes » (1 min 37, 20:00). Vérifiées.
- Les 19 vidéos Metricool précédentes de décembre sont « publiées », aucune erreur.
- Stats : Metricool toujours pas rafraîchi depuis le 26/12 (4 jours) : Al-Imran 195 (27/12), An-Nahl 97-98 (28/12) et toutes les manuelles depuis le 26/12 au soir absentes. Comme RIEN de nouveau n'apparaît (même pas les vidéos postées à la main), c'est un retard de synchronisation Metricool et pas un blocage. c0244 Al-Kahf 1-10, c0246 Sad 41-48, c0261 Al-Ahzab 35 : pas encore postées ? (impossible à savoir tant que Metricool est bloqué). Abonnés : 57 (25/12).
- File : il ne restait que des courtes prêtes → Maryam 1-15 (trop long avec Maher) raccourci en Maryam 2-6 (invocation de Zakariya, phrase complète) ; 6 vidéos lancées (c0275-c0280 : Maryam 2-6, Al-Baqara 45-46, Al-Ahqaf 15-16, At-Tawba 51, Al-Fatiha, An-Nisa 110).
- Tests courtes vs ~1 min et ancien vs nouveau visuel : pas encore assez de données.

## 2026-12-29 — point quotidien
- Metricool : pas de publication aujourd'hui (décembre 19/20, cible du jour 19 → quota respecté). Les 19 vidéos de décembre sont « publiées », aucune erreur.
- Vidéos manuelles pour Yanis : c0253 Al-Asr 1-3 « Le temps » (22 s, 13:00) et c0254 Ar-Ra'd 28-29 « Les cœurs s'apaisent » (28 s, 20:00). Vérifiées. Deux courtes aujourd'hui : aucune vidéo ~1 min dans la bonne durée.
- Problème : les passages « ~1 min » de 6-7 versets sortent trop longs avec Maher Al-Muaiqly : c0252 Al-Qasas 76-83 (2 min 40), c0265 Yusuf 36-42 (2 min 40), c0267 Sad 21-26 (1 min 45), c0269 Al-Baqara 67-73 (1 min 47) → écartées (a_valider). Pour les prochains passages ~1 min : 2 à 4 versets moyens. 4 vidéos en plus lancées (c0271-c0274, dont 2 de 3 et 6 versets), à vérifier demain.
- Stats : Metricool pas rafraîchi (dernière vidéo visible : c0258 du 26/12, 308 vues). Al-Imran 195 (27/12) et An-Nahl 97-98 (28/12) pas encore visibles. Manuelle c0244 Al-Kahf 1-10 (26/12 20:00) : pas encore dans les stats après 3 jours → pas encore postée ? (mais Metricool n'a rien de nouveau depuis le 26/12, à revoir). Abonnés : 57 (25/12).
- Tests courtes vs ~1 min et ancien vs nouveau visuel : pas encore assez de données.

## 2026-12-28 — point quotidien
- Metricool : c0264 An-Nahl 97-98 « Une vie heureuse » (courte, 23 s, nouveau visuel, fond doré) programmée aujourd'hui 18:00 (18 h = 1096, 10 h = 1089), id 489369224. Vérifiée. Décembre : 19/20 (cible du jour 19). Les 18 vidéos précédentes sont « publiées », aucune erreur.
- Vidéos manuelles pour Yanis : c0250 An-Naml 15-19 « Sulayman et la fourmi » (1 min 21, 13:00) et c0251 Al-Imran 173-174 « Allah nous suffit » (27 s, 20:00). Vérifiées.
- c0248 Maryam 41-50 écartée : 1 min 51, trop longue pour le format ~1 min (marquée a_valider dans la file).
- Stats : Metricool pas rafraîchi depuis hier (mêmes chiffres). Al-Imran 195 (27/12) pas encore visible (< 24 h). Manuelles : c0244 Al-Kahf 1-10 (26/12) pas encore dans les stats (2 jours, à revoir demain) ; c0246 et c0261 (27/12) pas encore. Abonnés : 57 (25/12).
- Tests courtes vs ~1 min et ancien vs nouveau visuel : pas encore assez de données.

## 2026-12-27 — point quotidien
- Metricool : c0259 Al-Imran 195 « Homme ou femme » (courte, 46 s, nouveau visuel) programmée aujourd'hui 10:00 (10 h = 816, 18 h = 677), id 487759731. Vérifiée. Décembre : 18/20 (cible du jour 18). Les 17 vidéos précédentes sont « publiées », aucune erreur.
- Stats rafraîchies : Al-Qiyama 20-40 (25/12) 679 vues, 15,5 % de j'aime ; Al-Mu'minun 1-12 (24/12) 698 vues, 17,2 % de j'aime. Abonnés : 57 (25/12, +4).
- Vidéo manuelle c0258 At-Tahrim 11 (24 s) postée par Yanis le 26/12 vers 13:57, légende « #islam » seulement : 308 vues, 16 j'aime (5,2 %) en moins d'un jour. c0244 Al-Kahf 1-10 (manuelle, 26/12 20:00) pas encore dans les stats (< 3 jours, normal).
- Problème trouvé : c0260 An-Nahl 97 « Une vie heureuse » avait le fond bleu nuit (le mot « heureuse » contient « heure », pris pour le Jugement). Corrigé dans generate.py (« heure » en mot entier, testé) ; vidéo refaite sous le nom c0264, c0260 jamais utilisée. Aucune autre vidéo prête touchée.
- c0246 Sad : prévue 41-44, la vidéo va jusqu'au verset 48 → légende 41 à 48.
- Tests courtes vs ~1 min et ancien vs nouveau visuel : pas encore assez de données (1 seule vidéo nouveau visuel dans les stats).

## 2026-12-26 — point quotidien
- Metricool : pas de publication aujourd'hui (décembre 17/20, cible du jour 17 → quota respecté). Les 17 vidéos de décembre sont « publiées », aucune erreur.
- Stats Metricool non rafraîchies depuis le 22/12 (dernières valeurs identiques, abonnés 53 au 21/12) : Al-Mu'minun 1-12 (24/12) et Al-Qiyama 20-40 (25/12) pas encore visibles — retard de synchronisation probable, pas un blocage. À revérifier demain.
- Vidéos manuelles préparées pour Yanis (nouveau visuel 25-12) : c0258 At-Tahrim 11 « L'invocation d'Assiya » (24 s, 13:00) et c0244 Al-Kahf 1-10 (1 min 37, 20:00). Vérifiées (texte lisible, mention en bas, son dès le début).
- Tests courtes vs ~1 min et ancien vs nouveau visuel : pas encore assez de données (premières vidéos nouveau visuel aujourd'hui). Aucun changement de generate.py.

## 2026-12-25 (soir) — analyse du public (captures TikTok de Yanis, 25/10-23/12)
- 22,2 K vues en 60 j (4 K sur les 7 derniers jours), 2,9 K j'aime, 58 commentaires, 38 partages, 101 vues du profil.
- Public : 64 % femmes, 35 % hommes. 25-34 ans 39 %, 18-24 ans 27,5 %, 35-44 ans 17,6 %, 45-54 ans 11,8 %. France 85 %, Belgique 5 %, La Réunion 1,3 %.
- Sources : « Pour toi » 94,6 %, recherche 3,9 %, profil 1,5 %, abonnés 0 %. Recherches : « sourate 59 verset 21 à 24 », « galou nouh », « Al baqarah 286 », « sourate taha », « muhammad hamidullah ».
- Changements : traduction française agrandie (jusqu'à 48 au lieu de 38), arabe un peu réduit ; fond doré chaud par défaut, fond nuit seulement pour Jugement/mort, plus de fond aurore bleu-violet ; titre et légende au format « Sourate X verset(s) … » (comme les recherches) ; 4 passages courts ajoutés (66:11, 3:195, 16:97, 33:35). Stock refait avec le nouveau visuel : c0243-c0257 (anciennes c0232-c0242 abandonnées, jamais publiées).

## 2026-12-25 (après-midi) — changement de stratégie avec Yanis
- Constat : vues plafonnées à 300-800. Meilleures vidéos = courtes et versets très connus (Al-Baqara 286 : 1 892 ; Ayat al-Kursi : 1 782 ; Al-Baqara 152-157 : 1 130). Longues 2-4 min souvent les plus faibles (Ar-Rahman 46-78 : 167 ; Yusuf 88-98 : 225).
- Décision de Yanis : alternance 1 courte / 1 d'environ 1 min, plus de longues ; il poste lui-même 1-2 vidéos de plus par jour.
- Fait : generate.py accepte "min_dur" par vidéo ; 21 passages courts ajoutés ; 6 courtes générées (c0237-c0242, 11 à 27 s, vérifiées) et intercalées avec c0232-c0236. Pour les prochaines courtes, minimum 18 s (le verset suivant est ajouté si besoin).
- Audience (sexe, âge, pays, source des vues, temps regardé) : VIDE dans Metricool, tous les indicateurs testés (TKDG, TKDC, TKDS, TKDV, TKPO13-23). Le compte n'est probablement pas en compte professionnel. Captures demandées à Yanis avant de changer le visuel.

## 2026-12-25 — point quotidien
- Publication : c0231 Al-Qiyama 20-40 « La mort » (Maher Al-Muaiqly, courte 1 min 11) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 1379, 18 h = 1222), id 485191881. Vidéo vérifiée (fond nuit, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 17/20 (cible du jour 17).
- Statuts Metricool : les 16 vidéos précédentes de décembre sont « publiées », aucune erreur. Stats par vidéo identiques à hier ; Al-Mu'minun 1-12 (24/12) pas encore visible (< 24 h, normal). Toujours absentes : Yunus 37:139-148, Al-Haqqa 13-37, Qaf 16-35 (ne pas republier).
- Noir-halo vs ancien style : inchangé (≈571 vs ≈667 vues, 15,3 % vs 12,2 % de j'aime). Aucun changement.
- Compte : 53 abonnés (21/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Stock : 5 prêtes (c0232-c0236), 49 passages libres → pas de génération.

## 2026-12-24 — point quotidien
- Publication : c0230 Al-Mu'minun 1-12 « Les croyants qui réussissent » (Maher Al-Muaiqly, courte 1 min 02) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 1471, 18 h = 1378), id 483714201. Vidéo vérifiée (fond noir halo, arabe et français lisibles et non coupés, mention en bas « (1–12) »). Décembre : 16/20 (cible du jour 16).
- Statuts Metricool : les 15 vidéos précédentes de décembre sont « publiées », aucune erreur. Stats par vidéo identiques à hier (Metricool pas encore rafraîchi). Toujours absentes : Yunus 37:139-148, Al-Haqqa 13-37, Qaf 16-35 (ne pas republier).
- Noir-halo vs ancien style : inchangé (≈571 vs ≈667 vues, 15,3 % vs 12,2 % de j'aime). Longues/courtes : pas d'écart net. Aucun changement.
- Compte : 53 abonnés (21/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Stock : 6 prêtes (c0231-c0236), 49 passages libres → pas de génération.

## 2026-12-23 — point quotidien
- Publication : aucune aujourd'hui. Décembre : 15/20, cible du jour 15 (arrondi sup. de 20×23/31) → on est pile dans le rythme.
- Statuts Metricool : les 15 vidéos de décembre sont « publiées », aucune erreur. Les stats par vidéo sont reparties : Az-Zumar 68-75 (705 vues), Ash-Shu'ara 69-89 (765), Al-Isra 23-28 (393), Al-Mu'minun 101-118 (711) et Al-Infitar 1-19 (442, < 24 h) sont bien là. Toujours absentes : Yunus 37:139-148, Al-Haqqa 13-37, Qaf 16-35 (déjà signalées, ne pas republier).
- Noir-halo (11 vidéos visibles) : 571 vues en moyenne, 15,3 % de j'aime ; ancien style (6 vidéos fin nov.–2/12) : 667 vues, 12,2 % de j'aime. Longues ≈ 557 vues, courtes ≈ 589 vues : pas d'écart net. Aucun changement.
- Compte : 53 abonnés (21/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Stock : 7 prêtes (c0230-c0236), 49 passages libres → pas de génération.

## 2026-12-22 — point quotidien
- Publication : c0229 Al-Infitar 1-19 « Le Jour du Jugement » (Maher Al-Muaiqly, courte 1 min 27) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 1136, 18 h = 1119), id 479854145. Vidéo vérifiée (titre en haut, fond nuit, arabe et français lisibles et non coupés, mention en bas). Décembre : 15/20 (cible du jour 15).
- Statuts Metricool : les 14 vidéos de décembre sont « publiées », aucune erreur. Stats par vidéo toujours figées depuis le 19/12 (mêmes chiffres) : Az-Zumar 68-75, Ash-Shu'ara 69-89, Al-Isra 23-28, Al-Mu'minun 101-118 pas encore visibles, non considérées bloquées. Toujours absentes : Yunus 37:139-148, Al-Haqqa 13-37, Qaf 16-35.
- Noir-halo vs ancien style : inchangé (534 vs ~665 vues, 17,0 % vs ~11,7 % de j'aime). Aucun changement.
- Compte : 50 abonnés (17/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : vides.
- Stock : 4 prêtes (c0230-c0233) → génération de 3 nouvelles lancée.

## 2026-12-21 — point quotidien
- Publication : c0228 Al-Mu'minun 101-118 « Le Jour du Jugement » (Maher Al-Muaiqly, longue 2 min 54) programmée aujourd'hui 18:00 (meilleur créneau : 18 h = 1096, 10 h = 1089), id 477952923. Vidéo vérifiée (titre en haut, fond nuit, arabe et français lisibles et non coupés, mention en bas, aucun silence). Décembre : 14/20 (cible du jour 14).
- Statuts Metricool : les 13 vidéos de décembre sont « publiées », aucune erreur. Metricool n'a toujours pas de nouvelles stats par vidéo depuis le 19/12 (chiffres identiques) : Az-Zumar 68-75, Ash-Shu'ara 69-89, Al-Isra 23-28 pas encore visibles, non considérées bloquées. Toujours absentes : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12) ; ne pas les republier.
- Noir-halo : 6 vidéos avec stats, 534 vues en moyenne, 17,0 % de j'aime. Ancien style : ~665 vues, ~11,7 % de j'aime. Plus de j'aime, pas plus de vues ; aucun changement. Format du 14/12 : pas encore assez de données.
- Compte : 50 abonnés (17/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : 5 prêtes (c0229-c0233) ; 52 passages libres.

## 2026-12-20 — point quotidien
- Publication : c0227 Al-Isra 23-28 « Les parents » (Maher Al-Muaiqly, courte 1 min 11) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 816, 18 h = 677), id 476661418. Vidéo vérifiée (titre en haut, fond doré, arabe et français lisibles et non coupés, mention en bas, aucun silence). Prévue 23-27, le générateur a ajouté le verset 28 pour dépasser 1 minute : légende et published.json indiquent 23-28. Décembre : 13/20 (cible du jour 13).
- Statuts Metricool : les 12 vidéos précédentes sont « publiées », aucune erreur. Az-Zumar 68-75 (18/12) et Ash-Shu'ara 69-89 (19/12) pas encore dans les stats, mais Metricool n'a aucune nouvelle donnée depuis hier : pas considérées bloquées, à vérifier demain. Toujours absentes : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12) ; ne pas les republier.
- Stats par vidéo identiques à hier. Noir-halo : 6 vidéos, 534 vues en moyenne, 17,0 % de j'aime, 14 partages (dont 12 sur Al-Baqara 152-157). Ancien style depuis le 20/11 : 8 vidéos Coran, 665 vues en moyenne, 11,8 % de j'aime, 5 partages. Plus de j'aime, pas plus de vues ; petit échantillon, aucun changement. Format du 14/12 : 1 seule vidéo avec stats, pas encore assez de données.
- Compte : 50 abonnés (17/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : 6 prêtes (c0228-c0233) ; 52 passages libres.

## 2026-12-19 — point quotidien
- Publication : c0226 Ash-Shu'ara 69-89 « L'histoire d'Ibrahim » (Maher Al-Muaiqly, courte 1 min 46) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 852, 18 h = 709), id 475523282. Vidéo vérifiée (titre en haut, fond lumière dorée, arabe et français lisibles et non coupés, mention en bas, aucun silence). Décembre : 12/20 (cible du jour 13).
- Statuts Metricool : les 11 vidéos précédentes sont « publiées », aucune erreur. Az-Zumar 68-75 (18/12 au soir) pas encore dans les stats : à surveiller demain. Toujours absentes : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12) ; ne pas les republier.
- Stats reparties. 1re vidéo du format du 14/12 (titre, couleurs) : Al-Imran 42-47, 364 vues / 61 j'aime (16,8 %) en moins de 2 jours ; pas encore assez de données sur ce format.
- Noir-halo : 6 vidéos, 534 vues en moyenne, 17,0 % de j'aime, 14 partages (dont 12 sur Al-Baqara 152-157, 1108 vues). Ancien style depuis le 19/11 : 9 vidéos Coran, 666 vues en moyenne, 11,6 % de j'aime, 6 partages. Plus de j'aime, pas plus de vues ; petit échantillon et vidéos plus récentes, aucun changement.
- Compte : 50 abonnés (17/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : 4 prêtes (c0227-c0230) + 3 en génération (c0231-c0233) ; 52 passages libres.

## 2026-12-18 — point quotidien
- Publication : c0224 Az-Zumar 68-75 « Le Jour du Jugement » (Maher Al-Muaiqly, longue 2 min 31) programmée aujourd'hui 18:00 (10 h = 1379, 18 h = 1222 ; soir pour une longue), id 473972544. Vidéo vérifiée (titre en haut, fond nuit étoilée, arabe et français lisibles et non coupés, mention en bas, aucun silence). Décembre : 11/20 (cible du jour 12).
- Statuts Metricool : les 10 vidéos précédentes sont « publiées », aucune erreur. c0225 Al-Imran 42-47 (17/12) bien publiée, pas encore dans les stats : normal, Metricool n'a aucune donnée après le 14/12. Toujours absentes : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12) ; ne pas les republier.
- Stats 30 j (chiffres inchangés depuis le 15/12) : noir-halo 5 vidéos, 558 vues en moyenne, 17,3 % de j'aime, 13 partages ; ancien style 9 vidéos Coran (fenêtre depuis le 18/11), 664 vues en moyenne, 11,6 % de j'aime, 6 partages. Petit échantillon, aucun changement.
- Compte : 50 abonnés (13/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : 5 prêtes (c0226-c0230) ; 55 passages libres.

## 2026-12-17 — reprise après la pause, 1re vidéo du format du 14/12
- Publication : c0225 Al-Imran 42-47 « L'annonce faite à Maryam » (Maher Al-Muaiqly, courte 1 min 19) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 1471, 18 h = 1378), id 472311204. Vidéo vérifiée (titre en haut, fond nuit étoilée, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 10/20 (cible du jour 11).
- Statuts Metricool : les 9 vidéos précédentes sont « publiées », aucune erreur. Toujours absentes des stats : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12). Cause inconnue ; ne pas les republier.
- Stats 30 j identiques aux 15 et 16/12 (Metricool n'a pas de nouvelle donnée). Noir-halo : 5 vidéos, 558 vues en moyenne, 17,3 % de j'aime, 13 partages. Ancien style : 10 vidéos Coran (sans la vidéo personnelle du 26/11), 687 vues en moyenne, 13,0 % de j'aime, 8 partages. Petit échantillon, aucun changement.
- Compte : 50 abonnés (13/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Dans published.json, « format »: « theme-titre-couleurs » repère les vidéos du format du 14/12, à comparer dès ~5 vidéos avec stats. Stock : 6 prêtes (c0224, c0226-c0230) ; 55 passages libres.

## 2026-12-16 — pause de 48 h respectée (pas de publication)
- Publication : aucune, 2e jour de la pause décidée le 15/12 (Qaf 16-35 absente des stats). Reprise prévue le 17/12 avec c0225 (Al-Imran 42-47).
- Correction du compteur : décembre = 9/20 dans Metricool (1, 2, 6, 7, 8, 9, 12, 13, 14/12), et non 10 comme noté les 14 et 15/12. Cible du jour : 11.
- Statuts Metricool : les 9 vidéos sont « publiées », aucune erreur, rien de programmé. Toujours absentes des stats : Yunus 37:139-148 (01/12), Al-Haqqa 13-37 (07/12), Qaf 16-35 (09/12), soit 3 sur 9 ce mois-ci. Cause inconnue (pages TikTok non consultables d'ici) ; ne pas les republier.
- Stats 30 j identiques à hier (Metricool n'a pas de nouvelle donnée) : même comparaison noir-halo / ancien style que le 15/12, aucun changement.
- Compte : 50 abonnés (13/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : 7 prêtes (c0225, c0224, c0226-c0230) ; 55 passages libres.

## 2026-12-15 — ⚠ « Qaf 16-35 » (09/12) absente des stats → pause de 48 h
- Les stats Metricool sont reparties : les vidéos des 12, 13 et 14/12 y sont, mais PAS Qaf 16-35 (09/12 18:00, id 460359566, https://www.tiktok.com/@lem7710/video/7717353077057031446) → traitée comme bloquée / retirée (motif et état du son non vérifiables d'ici). Al-Haqqa 13-37 (07/12) toujours absente aussi. Ne republier ni l'une ni l'autre.
- Règle appliquée : rien n'était programmé (rien à mettre en brouillon) ; PAS de publication les 15 et 16/12, reprise prévue le 17/12 avec c0225. De toute façon la cible du jour était déjà atteinte : décembre 10/20 (cible 10). Yanis prévenu.
- Les autres vidéos de Maher sont bien dans les stats → récitateur inchangé (pas de preuve de son retiré).
- Vidéos noir-halo : Yusuf 88-98 202 vues / 39 j'aime (moins d'un jour) ; Al-Baqara 152-157 1077 / 186 / 11 partages (la plus vue des 30 derniers jours) ; Ar-Rahman 46-78 154 / 47 (faible) ; Ya-Sin 77-83 591 / 68 ; Az-Zukhruf 67-80 764 / 141 / 2 partages.
- Première comparaison (petit échantillon, vidéos absentes non comptées) : noir-halo 5 vidéos, 558 vues en moyenne (647 sans Yusuf, trop récente), 17,3 % de j'aime, 13 partages (dont 11 sur une seule) ; ancien style 11 vidéos, 689 vues en moyenne, 12,6 % de j'aime, 8 partages. Plus de j'aime, mais pas plus de vues. Aucun changement : le format du 14/12 (titre, couleurs, fond par thème) n'a pas encore été publié.
- Compte : 50 abonnés (13/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Stock : c0225, c0224, c0226-c0230 (7 prêtes) ; 55 passages libres. c0225 (Al-Imran 42-47, 1 min 19) vérifiée d'avance : texte arabe et français lisibles, non coupés, mention en bas.

## 2026-12-14 (soir) — NOUVEAU FORMAT demandé par Yanis (vues bloquées autour de 700)
- Constat après 1 mois (~70 vidéos) : vues entre 250 et 1 800, le plus souvent 600-900, quelle que soit la durée (Al-Waqi'a 6 min = 513 vues, Ya-Sin 1 min = 588). Les j'aime sont bons (10-18 %), donc le contenu plaît, mais TikTok ne pousse pas plus loin : il faut garder les gens plus longtemps. Temps moyen regardé et % jusqu'au bout : toujours absents dans Metricool.
- Changements (choix de Yanis) : titre du thème en haut pendant toute la vidéo ; mots forts de la traduction en couleur (rouge : mort, Jugement, Enfer, châtiment… ; doré : Paradis, pardon, miséricorde, patience…) ; fond selon le thème (Jugement/mort -> nuit étoilée ou aurore, paradis/miséricorde -> lumière dorée, le reste en alternance) ; vidéos plus courtes : 2 courtes (60-90 s) pour 1 longue.
- Réglages dans coran/config.json (fond "theme", titre_haut, mots_couleur). Ancien stock c0219-c0223 remplacé par c0224-c0228 (mêmes passages, nouveau format) + c0229-c0230. passages.json réordonné : courte, courte, longue.
- À suivre : comparer les vidéos à partir de c0224 avec les précédentes noir-halo dès ~5 vidéos avec stats.

## 2026-12-14 — point quotidien
- Publication : c0218 Yusuf 88-98 (Maher Al-Muaiqly, noir-halo, longue 2 min 29) programmée aujourd'hui 18:00 (18 h = 1096, 10 h = 1089 ; soir pour une longue), id 467135056. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 10/20 (cible du jour 10).
- Statuts Metricool : toutes les vidéos de décembre « publiées », aucune erreur ni son retiré.
- Stats 30 j : toujours rien après le 08/12 dans Metricool (Qaf 16-35, Ar-Rahman 46-78, Al-Baqara 152-157 en attente ; Al-Haqqa 13-37 toujours absente). Ya-Sin 77-83 : 588 vues / 68 j'aime ; Az-Zukhruf 67-80 : 759 vues / 140 j'aime (18 %) / 2 partages.
- Compte : 48 abonnés (10/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo avec stats). Aucun changement. Stock : c0219-c0223 (5 prêtes) ; 57 passages libres.

## 2026-12-13 — point quotidien
- Publication : c0217 Al-Baqara 152-157 (Maher Al-Muaiqly, noir-halo, courte 1 min 13) programmée aujourd'hui 10:00 (meilleur créneau : 10 h = 816, 18 h = 677), id 465916597. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 9/20 (cible du jour 9).
- Statuts Metricool : toutes les vidéos de décembre « publiées », aucune erreur.
- Stats 30 j : Metricool n'a toujours aucune vidéo après le 08/12 (Ya-Sin 77-83 588 vues / 68 j'aime ; Az-Zukhruf 67-80 759 vues / 140 j'aime / 2 partages). Qaf 16-35 et Ar-Rahman 46-78 pas encore dans les stats (retard Metricool). Al-Haqqa 13-37 toujours absente.
- Compte : 48 abonnés (10/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo avec stats). Aucun changement. Stock : c0218-c0223 (6 prêtes) ; 57 passages libres.

## 2026-12-12 — reprise après la pause
- Publication : c0216 Ar-Rahman 46-78 (Maher Al-Muaiqly, noir-halo, longue 2 min 55) programmée aujourd'hui 18:00 (soir pour une longue ; 10 h = 852, 18 h = 709), id 464876593. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 7/20 (cible du jour 8).
- Statuts Metricool : toutes les vidéos de décembre « publiées », aucune erreur.
- Stats 30 j : Az-Zukhruf 67-80 759 vues / 140 j'aime (18,4 %) / 2 partages ; Ya-Sin 77-83 588 vues / 68 j'aime (11,6 %). Al-Haqqa 13-37 toujours absente. ⚠ Qaf 16-35 (09/12) pas encore dans les stats (Metricool n'a aucune vidéo après le 08/12, donc retard possible) → à surveiller ; si elle reste absente quand une vidéo plus récente apparaît, la traiter comme bloquée.
- Compte : 48 abonnés (10/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo avec stats). Aucun changement. Stock : c0217-c0220 (4 prêtes) → génération de 3 de plus lancée.

## 2026-12-11 — pause de 48 h respectée (pas de publication)
- Pas de publication aujourd'hui : pause décidée le 10/12 après l'absence d'Al-Haqqa 13-37 dans les stats. Reprise prévue le 12/12 avec c0216 (Ar-Rahman 46-78), sauf nouveau souci.
- Statuts Metricool : toutes les vidéos de décembre « publiées », aucune erreur. Décembre : 6/20 (cible du jour 8).
- Stats 30 j identiques à hier (Metricool n'a pas de nouvelle donnée) : Az-Zukhruf 67-80 749 vues / 139 j'aime (18,6 %) ; Ya-Sin 77-83 585 vues / 67 j'aime (11,5 %). Al-Haqqa 13-37 toujours absente. Qaf 16-35 (09/12 18:00) pas encore dans les stats → à vérifier demain avant de publier ; si toujours absente alors que des vidéos plus récentes… (il n'y en a pas) → regarder si Metricool a avancé.
- Compte : 47 abonnés (08/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo avec stats). Aucun changement. Stock : c0216-c0220 (5 prêtes) ; 60 passages libres.

## 2026-12-10 — ⚠ « Al-Haqqa 13-37 » (07/12) absente des stats → pause de 48 h
- Les stats Metricool sont reparties : Az-Zukhruf 67-80 (06/12) 749 vues / 139 j'aime (18,6 %) / 2 partages ; Ya-Sin 77-83 (08/12) 585 vues / 67 j'aime (11,5 %). Mais Al-Haqqa 13-37 (07/12, Maher, noir-halo, https://www.tiktok.com/@lem7710/video/7716614371111095574) n'y est PAS alors que la vidéo du lendemain y est → probablement bloquée / retirée par TikTok (ou son retiré). Qaf 16-35 (09/12 18:00) pas encore dans les stats (trop récente, à vérifier demain).
- Metricool donne toutes les vidéos « publiées », aucune erreur. Impossible de vérifier TikTok directement d'ici.
- Règle appliquée : rien de programmé dans les 48 h (rien à mettre en brouillon) ; PAS de publication aujourd'hui ni demain, reprise prévue le 12/12 avec c0216 (Ar-Rahman 46-78). Yanis prévenu (motif dans TikTok + appel). Ne jamais republier Al-Haqqa 13-37.
- Les 2 autres vidéos Maher ont gardé leur son → pas de changement de récitateur pour l'instant.
- Décembre : 6/20 (cible du jour 7). Compte : 47 abonnés (08/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo avec stats). Premier signe : Az-Zukhruf a le meilleur % de j'aime du mois après Al-Muzzammil et Nouh. Aucun changement. Stock : c0216-c0220 (5 prêtes) ; 60 passages libres.

## 2026-12-09 — point quotidien
- Publication : c0215 Qaf 16-35 (Maher Al-Muaiqly, noir-halo, longue 2 min 23) programmée aujourd'hui 18:00 (soir pour une longue ; 10 h = 1432, 18 h = 1386), id 460359566. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 6/20 (cible du jour 6).
- Statuts : 01/12, 02/12, 06/12, 07/12 et 08/12 « publiées », aucune erreur.
- ⚠ Stats Metricool toujours bloquées au 02/12 (aucune vidéo après, compte : dernier relevé 05/12, 47 abonnés). Les 3 vidéos noir-halo n'y sont pas, mais aucune vidéo d'après le 02/12 n'y est → retard de Metricool plutôt que blocage. À vérifier par Yanis directement dans TikTok.
- Stats 30 j inchangées : Nouh 1 224 vues ; Al-Muzzammil 888 ; 'Issa 767 ; Moussa et Al-Khidr 765 ; Ibrahim et le feu 747. Temps moyen regardé, % jusqu'au bout, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données. Aucun changement. Stock : c0216-c0220 (5 prêtes) ; 60 passages libres.

## 2026-12-08 — point quotidien
- Publication : c0214 Ya-Sin 77-83 (Maher Al-Muaiqly, noir-halo, courte 1 min 07) programmée aujourd'hui 10:00 (meilleur créneau du jour : 10 h = 1136, 18 h = 1119), id 458875746. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 5/20 (cible du jour 6).
- Statuts : 01/12, 02/12, 06/12 (Az-Zukhruf) et 07/12 (Al-Haqqa) « publiées », aucune erreur. Les deux vidéos noir-halo ne sont toujours pas dans les stats Metricool (rien après le 02/12) → retard de Metricool probable, à surveiller.
- Stats 30 j inchangées : Nouh 1 224 vues ; Al-Muzzammil 888 ; 'Issa 767 ; Moussa et Al-Khidr 765 ; Ibrahim et le feu 747. Compte : 47 abonnés (05/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : vides.
- Ancien / nouveau style : pas encore assez de données (2 vidéos noir-halo publiées, sans stats). Aucun changement. Stock : c0215-c0220 (6 prêtes) ; 60 passages libres.

## 2026-12-07 — point quotidien
- Publication : c0213 Al-Haqqa 13-37 (Maher Al-Muaiqly, noir-halo, longue 2 min 06) programmée aujourd'hui 18:00 (meilleure heure du jour, soir pour une longue), id 457239413. Vidéo vérifiée (fond noir + halo, arabe et français lisibles et non coupés, mention en bas, son dès le début). Décembre : 4/20 (cible du jour 5).
- Statuts : 01/12, 02/12 et 06/12 (Az-Zukhruf, 1re Maher noir-halo) « publiées », aucune erreur. Az-Zukhruf pas encore dans les stats (Metricool n'a rien après le 02/12) → son à surveiller.
- Stats 30 j inchangées : Nouh 1 224 ; Al-Muzzammil 888 ; 'Issa 767 ; Moussa et Al-Khidr 765 ; Ibrahim et le feu 747. Compte : 47 abonnés (05/12). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Ancien / nouveau style : pas encore assez de données (1 seule vidéo noir-halo publiée). Aucun changement. Stock : c0214-c0217 (4 prêtes) → génération de 3 de plus lancée ; 63 passages libres.

## 2026-12-06 (fin d'après-midi) — marges encore plus larges (Yanis : « pas gêné par les touches sur le côté ? »)
- Sur les téléphones allongés, TikTok recadre les côtés (~95 px de chaque côté) : la colonne de boutons arrive vers x 880. Texte arabe limité à 640 px de large, traduction 620 px (x ≈ 220-860), mention en bas décalée à x 130. Vérifié avec une maquette des zones TikTok.
- c0206-c0211 marquées "ancien_style", refaites en c0212-c0217. Post de 18:00 = c0212 (id Metricool 456507190).

## 2026-12-06 (après-midi) — texte plus petit (demande de Yanis : « trop gros, sur TikTok les gens le verront mal »)
- generate.py (layout_noir) : arabe 92 → 66 px max, traduction 46 → 38 px max, marges larges (texte dans 780-830 px au centre), bloc entre y 430 et 1330, mention en bas remontée à y 1400 (28 px) → rien sous les boutons TikTok à droite ni sous la légende en bas.
- c0195-c0200 (ancienne taille) marquées "ancien_style" ; refaites en c0206-c0211 (mêmes passages, même ordre). Le post de 18:00 utilise maintenant c0206 (id Metricool 456470963).

## 2026-12-06 — point quotidien (reprise après la pause)
- Publication : c0195 Az-Zukhruf 67-80 (Maher Al-Muaiqly, noir-halo, longue 1 min 59) programmée aujourd'hui 18:00 (soir pour une longue ; 10:00 déjà trop proche), id 456088644. Vidéo vérifiée (fond noir + halo, arabe et français lisibles, mention en bas, son dès le début, finit à 43:80). Décembre : 3/20 (cible du jour 4).
- 1re vidéo Maher depuis la migration : surveiller dès demain que le son n'est pas retiré (déjà arrivé en octobre sur une vidéo Maher).
- Statuts : 01/12 et 02/12 « publiées », aucune erreur. Yunus (01/12) toujours absent des stats → ne pas republier.
- Stats 30 j : inchangées (Metricool n'a rien après le 02/12). Nouh 1 221 ; Al-Muzzammil 888 ; Moussa et Al-Khidr 761 ; 'Issa 759 ; Ibrahim et le feu 742.
- Compte : 48 abonnés (02/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : toujours vides.
- Ancien / nouveau style : pas encore assez de données. Aucun changement. Stock : c0196-c0200 (5 prêtes), 63 passages libres.

## 2026-12-05 (matin) — point quotidien
- Publication : aucune (fin de la pause de 48 h décidée le 04/12 après l'absence de « Yunus et le poisson » dans les stats). Reprise le 06/12 avec c0195 (Az-Zukhruf 67-80, Maher, noir-halo). Décembre : 2/20 (cible du jour 4).
- Statuts Metricool : 01/12 et 02/12 « publiées », aucune erreur, rien de programmé. Yunus (01/12) toujours absent des stats → ne pas republier.
- Stats 30 j identiques à hier (Metricool n'a rien après le 02/12) : Nouh 1 221 ; Al-Muzzammil 888 ; Moussa et Al-Khidr 761 ; 'Issa 759 / 129 j'aime ; Ibrahim et le feu 742 ; Madyan 706 ; Al-Imran 706 ; Youssouf parents 705 ; Adam 689 ; Luqman 672 ; Ya-Sin 668 ; Ta-Ha 641 ; Ibrahim 640 ; Magiciens 603 ; Ibrahim et son fils 563 ; Al-Waqi'a 510.
- Compte : 48 abonnés (02/12). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : toujours vides.
- Ancien / nouveau style : pas encore assez de données (0 vidéo noir-halo publiée). Aucun changement. Stock : c0195-c0200 (6 prêtes), 63 passages libres.

## 2026-12-05 (suite) — style original « scene-vivante » (Yanis : « fais mieux, cherche une originalité »)
- Concept : UN seul paysage lumineux (crépuscule, soleil, montagnes, mer, étoiles) qui se transforme au rythme des versets. Chaque événement se déclenche quand le mot apparaît dans la traduction affichée (coran/scene.py) : soleil qui s'enroule et s'éteint, étoiles qui tombent, montagnes en poussière, mer qui s'embrase, pages qui s'ouvrent, ciel qui se déchire, braises, lanternes du Paradis, tout s'efface (« chaque âme saura »), planètes, nuit, puis l'aube qui se lève jusqu'à la fin.
- Test : c0205 Sourate At-Takwir en entier (1-29), Maher, 1 min 45. Les 15 événements se sont déclenchés dans l'ordre, au bon verset. En attente de l'avis de Yanis ("a_valider"). Série possible avec la même mécanique : Al-Infitar, Al-Inshiqaq, Az-Zalzala, Al-Qari'a.

## 2026-12-05 — nouveau style « etoiles-neon » préparé (modèle envoyé par Yanis : Al-Imran 139-140 de @cj.v1ce, 54 s)
- Modèle : fond noir étoilé, court morceau de verset en haut avec mots colorés, traduction juste dessous, petite animation au trait lumineux qui illustre le sens (escalier, balance, roue jour/nuit, lanternes, « الله » entouré de particules), personnages en bâtonnets.
- Fait : coran/neon.py + option "style": "etoiles-neon" par vidéo dans queue.json. Découpage uniquement aux pauses marquées du texte arabe (le français reste aligné), mots arabes colorés au fil de la récitation, « Allah » en doré dans la traduction, 14 illustrations choisies selon les mots de la traduction. Sans personnages.
- Test : c0203 (Al-Imran 139-144, Maher, 1 min 24), en attente de l'avis de Yanis ("a_valider" : jamais publiée automatiquement). c0201/c0202 = essais intermédiaires, écartés.

## 2026-12-04 — ⚠ vidéo « Yunus et le poisson » (01/12) absente des stats → pause de 48 h
- Metricool la donne « publiée » (https://www.tiktok.com/@lem7710/video/7714259734634745110) mais elle n'apparaît toujours pas dans les stats, alors que « La réponse de 'Issa » (02/12, publiée après) y est (759 vues). Probablement retirée / bloquée par TikTok (ou son retiré). Récitateur : Al-Minshawi (ancien style), pas Maher.
- Règle appliquée : aucune vidéo programmée dans les 48 h (rien à mettre en brouillon) et PAS de publication aujourd'hui ni demain. Reprise prévue le 06/12 avec c0195 (Az-Zukhruf 67-80, Maher, noir-halo), sauf nouveau problème. Yanis prévenu : vérifier le motif dans TikTok (Profil → ☰ → Paramètres → Statut du compte) et faire appel.
- Décembre : 2/20 publications (cible du jour 3).
- Stats 30 j (vues / j'aime / partages) : Nouh 1 221 / 260 / 2 ; Al-Muzzammil 888 / 197 / 2 ; Moussa et Al-Khidr 761 / 50 ; 'Issa 759 / 129 / 1 ; Ibrahim et le feu 742 / 108 / 1 ; Madyan 706 / 95 ; Al-Imran 706 / 96 ; Youssouf parents 705 / 66 ; Adam 689 ; Luqman 672 ; Ya-Sin 668 ; Ta-Ha 641 ; Ibrahim 640 ; Magiciens 603 ; Ibrahim et son fils 563 ; Al-Waqi'a 510 ; Youssouf début 325.
- Compte : 48 abonnés (02/12, +4 depuis le 30/11). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : toujours vides dans Metricool.
- Comparaison ancien / nouveau style : pas encore assez de données (0 vidéo noir-halo publiée). Stock prêt : c0195-c0200 (6 vidéos), 64 passages libres.

## 2026-12-03 — MIGRATION au style « noir-halo » + Maher Al-Muaiqly (demande de Yanis du 02/12)
- generate.py : nouveau fond HaloBackground (noir profond + halo chaud rouge-orangé très sombre au centre, qui « respire » sur ~10 s), un verset à la fois, arabe blanc en police Amiri Quran (avec ﴿n﴾), traduction Hamidullah en blanc (Amiri, à empattements), fondu doux 0,45 s, petite mention en italique en bas à gauche « Sourate X (v–v) • Maher Al-Muaiqly ». Polices livrées dans coran/fonts (licence OFL). Récitation dès la 1re image.
- config.json : "style": "noir-halo", récitateur unique Maher Al-Muaiqly (MaherAlMuaiqly128kbps) ; secours si son retiré : Yasser Ad-Dossari puis Mishary Alafasy. ⚠ Historique : en octobre, TikTok avait retiré le son d'une vidéo Maher (c0039) et d'une Dossari (c0036) — à surveiller de près sur les premières vidéos.
- queue.json : 45 vidéos ancien style non publiées retirées. passages.json : 22 passages en tête (Jour du Jugement, mort, paradis, prophètes, réconfort ; ~2 longues pour 1 courte), tous Maher, plus les anciens passages libres passés à Maher.
- Test via Actions : c0195 Az-Zukhruf 67-80 (1 min 59), c0196 Al-Haqqa 13-37 (2 min 06), c0197 Ya-Sin 77-83 (1 min 07). Images vérifiées (début, milieu, fin) : texte arabe bien formé, traduction lisible, halo discret, son dès le début. c0198-c0200 lancées pour le stock.
- Publication : aucune aujourd'hui (décembre 2/20, cible du jour 2). Prochaine : c0195 demain.
- Statuts Metricool : 28/11, 29/11, 01/12, 02/12 « publiées ». Yunus (01/12) et 'Issa (02/12) pas encore dans les stats, mais les stats du compte s'arrêtent au 30/11 → retard Metricool probable, à revérifier demain.
- Stats 30 j (vues / j'aime / partages) : Nouh 1 216 / 260 / 2 ; Al-Muzzammil 886 / 197 / 2 ; Moussa et Al-Khidr 760 / 50 ; Ibrahim et le feu 734 / 108 / 1 ; Madyan 706 / 95 ; Al-Imran 705 / 96 ; Youssouf parents 703 / 66 ; Adam 688 / 83 ; Luqman 671 / 65 ; Ya-Sin 667 / 79 ; Ta-Ha 639 ; Ibrahim 639 ; Magiciens 596 ; Ibrahim et son fils 561 ; Al-Waqi'a 506 / 62.
- Compte : 44 abonnés (30/11). Temps moyen regardé, % jusqu'au bout, enregistrements, sexe, pays : toujours vides dans Metricool.
- Comparaison ancien / nouveau style : pas encore assez de données (0 vidéo noir-halo publiée).

## 2026-12-02 (après-midi) — texte plus petit et plus bas (demande de Yanis)
- Yanis : « baisse le texte » puis « rétrécis le texte ». generate.py (style minimal) : taille max de l'arabe 118 → 88, de la traduction 56 → 42 ; zone de texte commence plus bas (y 220 → 380), donc le bloc est centré plus bas. Les longs versets gardent les petites tailles.
- Les vidéos prêtes c0171-c0182 (ancienne taille) sont marquées "ancien_style" ; refaites avec le nouveau réglage sous c0183-c0194 (mêmes passages, même ordre). c0170 était déjà publiée (10:00) à l'ancienne taille.

## 2026-12-02 — point quotidien
- Publication : c0170 « La réponse de 'Issa » (Al-Ma'ida 5:116-120, Alafasy, courte 2 min 20, fond noir style minimal) programmée aujourd'hui 10:00 (meilleure heure Metricool), id 450502706. Vidéo vérifiée (texte lisible, finit à 5:120, rien d'autre à l'écran). Décembre : 2/20.
- Statuts : tout « publié », aucune erreur. c0166 Ibrahim et le feu est bien dans les stats (734 vues, 108 j'aime) → pas bloquée. c0167 Yunus (01/12) pas encore dans les stats (décalage Metricool habituel).
- Stats 30 j : Nouh 1 216 ; Al-Muzzammil 886 ; Moussa et Al-Khidr 760 ; Ibrahim et le feu 734 ; Madyan 706 ; Al-Imran 705 ; Youssouf 703 ; Adam 688 ; Luqman 671 ; Ya-Sin 667 ; Ta-Ha 639 ; Ibrahim 639 ; Moussa et les magiciens 596 ; Ibrahim et son fils 561 ; Al-Waqi'a 506.
- Tendance : les longues récits (Nouh, Muzzammil, Ibrahim et le feu) ont le plus de j'aime ; les courtes tiennent autour de 550-750 vues. On garde 1 longue / 2 courtes. Une publication manuelle « Al hamdulilah » (26/11, pas de la tâche) est ignorée.
- Compte : 44 abonnés (30/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Aucun changement. Stock : 12 vidéos prêtes (fond noir), 35 passages libres.

## 2026-12-01 (après-midi) — NOUVEAU STYLE demandé par Yanis : fond noir, verset + traduction uniquement
- Demande de Yanis : « comme au début, fond noir, que le verset et la traduction, c'est tout ». config.json "minimal": true → generate.py : fond noir uni, plus d'en-tête (nom de sourate / référence), plus de titre de thème, plus de crédits en bas, plus de barre de progression. Restent : texte arabe (avec numéro de verset) + traduction Hamidullah (les longs versets restent découpés en plusieurs écrans). Le récitateur et le traducteur restent cités dans la légende TikTok.
- Les fonds (nature / photos La Mecque) ne sont plus utilisés tant que "minimal" est vrai : la vérification « fond sans texte ni personne » est sans objet ; vérifier seulement texte lisible, bonne fin de passage, rien d'autre à l'écran.
- Toutes les vidéos prêtes à l'ancien style sont marquées "ancien_style" dans queue.json (plan.py les ignore, ne pas les publier).
- Nouvelles vidéos (fond noir) dans l'ordre : c0170 'Issa 5:116-120, c0171 Nouh et son fils 11:36-48 (longue), c0172 Ayyoub 38:41-44, c0173 Sulayman et la fourmi 27:15-19, c0174 Sulayman et la reine de Saba 27:20-44 (longue), c0175 Qarun 28:76-83, c0176 Youssouf en prison 12:36-42, c0177 Dawud 38:21-26, c0178 Moussa et la vache 2:67-73, puis c0179 début d'Al-Kahf, c0180 mère de Maryam, c0181 An-Naba (longue), c0182 Parmi Ses signes 30:20-25.
- Générées et vérifiées (fond noir, rien d'autre que verset + traduction, chaque vidéo finit sur le bon verset). Attention légendes : c0172 Ayyoub va jusqu'à 38:46 (prolongée pour dépasser 1 min) → légende « (38:41-46) » ; c0174 reine de Saba dure 7 min 58 (plus que 6 min) : si TikTok/Metricool la refuse, publier la suivante et le noter.

## 2026-12-01 (matin) — point quotidien
- Publication : c0167 « Yunus et le poisson » (As-Saffat 37:139-148, Al-Minshawi, courte 1 min 04, fond photo La Mecque mk4) programmée aujourd'hui 10:00 (meilleure heure Metricool du jour), id 448892289. Vidéo vérifiée (texte lisible, finit à 37:148, aucune personne, aucun appel). Décembre : 1/20.
- Statuts Metricool : toutes les vidéos des derniers jours « publiées », aucune erreur. c0166 Ibrahim et le feu (29/11) pas encore dans les stats, mais Metricool n'a pas de données après le 28/11 (décalage) → pas considérée bloquée, à revérifier demain.
- Stats : Nouh 1 210 / 258 j'aime ; Al-Muzzammil 883 / 197 ; Moussa et Al-Khidr 759 ; Al-Baqara 2:127-129 710 ; Madyan 705 ; Youssouf 702 ; Al-Imran 698 ; Adam 686 ; Luqman 671 ; Ya-Sin 665 ; Ibrahim 637 ; Ta-Ha 635 ; Moussa et les magiciens 588 ; Ibrahim et son fils 561 ; Al-Waqi'a 505.
- Compte : 44 abonnés (27/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Aucun changement (on garde 1 longue / 2 courtes). Stock : 15 vidéos prêtes, 42 passages libres.

## 2026-11-30 (matin) — point quotidien
- Publication : aucune. Novembre 20/20 (quota atteint, cible du jour 20). Reprise le 1er décembre (compteur remis à zéro).
- Statuts Metricool : les 20 vidéos de novembre « publiées », aucune erreur. c0166 Ibrahim et le feu (29/11, lien TikTok présent) pas encore dans les stats (décalage habituel d'1-2 jours) → pas considérée bloquée. c0144 Az-Zumar, c0138, c0128 toujours absentes (ne pas republier). c0130 reste en brouillon.
- Stats identiques à hier : Nouh 1 210 vues / 258 j'aime ; Al-Muzzammil 883 / 197 ; Moussa et Al-Khidr 759 ; Al-Baqara 2:127-129 710 ; Madyan 705 ; Youssouf 12:100-101 702 ; Al-Imran 698 ; Adam 686 ; Luqman 671 ; Ya-Sin 665 ; Ibrahim 637 ; Ta-Ha 635 ; Moussa et les magiciens 588 ; Ibrahim et son fils 561 ; Al-Waqi'a 505.
- Compte : 44 abonnés (27/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Bilan novembre : les 2 meilleures vidéos sont des longues (Nouh, Al-Muzzammil) avec beaucoup plus de j'aime ; les courtes tournent autour de 560-760 vues. On garde la proportion 1 longue / 2 courtes. Aucun changement de file ni de generate.py.
- Stock : 16 vidéos prêtes (prochaine : c0167 Yunus et le poisson), 42 passages libres.

## 2026-11-29 (matin) — point quotidien
- Publication : c0166 « Ibrahim et le feu » (Al-Anbiyaa 21:51-70, Alafasy, LONGUE 3 min 42, fond photo La Mecque mk6) programmée aujourd'hui 18:00 (longue → soir ; 18 h meilleure heure du soir Metricool), id 446124104. Vidéo vérifiée (texte lisible, se termine bien à 21:70, aucune personne, aucun appel). Novembre : 20/20 → quota du mois atteint, plus rien jusqu'au 1er décembre.
- Statuts Metricool : aucune erreur (toutes les vidéos de novembre « publiées »). Stats à jour : c0165 Moussa et les magiciens 588 vues / 45 j'aime (1 jour) ; c0164 Ibrahim et son fils 561 / 43 ; c0149 Al-Waqi'a 505 / 62. c0144 Az-Zumar, c0138, c0128 toujours absentes (ne pas republier). c0130 reste en brouillon.
- Autres : Nouh 1 210 / 258 ; Al-Muzzammil 883 / 197 ; Moussa et Al-Khidr 759 ; Al-Baqara 2:127-129 710 ; Madyan 705 ; Youssouf 12:100-101 702 ; Al-Imran 698 ; Adam 686 ; Luqman 671 ; Ya-Sin 665 ; Ibrahim 637 ; Ta-Ha 635.
- Une vidéo « Al hamdulilah » (26/11, avec #fyp) n'est pas de la tâche (publiée à la main par Yanis) : 682 vues, ignorée dans l'analyse.
- Compte : 44 abonnés (27/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Premiers retours série « prophètes » + photos La Mecque : départ ~560-590 vues en 1-2 jours, dans la moyenne des courtes ; à confirmer. Aucun changement de file ni de generate.py.
- Stock : 16 vidéos prêtes, 42 passages libres.

## 2026-11-28 (matin) — point quotidien
- Publication : c0165 « Moussa et les magiciens » (Ta-Ha 20:65-73, Ash-Shatri, courte 2 min 32, fond photo La Mecque mk2) programmée aujourd'hui 10:00 (meilleure heure Metricool), id 445170715. Vidéo vérifiée (texte lisible, aucune personne, aucun appel). Novembre : 19/20 (cible du jour 19).
- Statuts Metricool : aucune erreur (c0131 à c0164 « publiées », c0164 Ibrahim et son fils publiée le 27/11 avec lien TikTok). Stats identiques à hier (figées vers le 25/11) : c0149 Al-Waqi'a et c0164 pas encore dans les stats → pas considérées bloquées tant que les stats ne bougent pas. c0144, c0138, c0128 toujours absentes (ne pas republier). c0130 reste en brouillon.
- Stats inchangées : Nouh 1 200 vues / 258 j'aime ; Al-Muzzammil 881 / 197 ; Al-Kahf 757 ; Al-Baqara 2:127-129 709 ; Madyan 702 ; Youssouf 12:100-101 700 ; Al-Imran 685 ; Adam 682 ; Luqman 669 ; Ya-Sin 663 ; Ibrahim 635 ; Ta-Ha 628.
- Compte : 43 abonnés (dernier chiffre 24/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Aucun changement de file ni de generate.py. Stock : 17 vidéos prêtes, 42 passages libres.

## 2026-11-27 (matin) — point quotidien
- Publication : c0164 « Ibrahim et son fils » (As-Saffat 37:99-111, Alafasy, courte 2 min 04, fond photo de La Mecque mk5) programmée aujourd'hui 10:00 (meilleure heure Metricool), id 443960351. Vidéo vérifiée (texte lisible, découpage en écrans courts OK, aucune personne visible, aucun appel). Novembre : 18/20 (cible du jour 18).
- Statuts Metricool : aucune erreur (c0131 à c0149 « publiées »). c0149 Al-Waqi'a (26/11 18:00) pas encore dans les stats (normal, 1 jour). c0144 Az-Zumar, c0138, c0128 toujours absentes (ne pas republier). c0130 reste en brouillon.
- Stats : Al-Imran 3:190-194 685 vues / 96 j'aime (stable) ; Nouh 1 200 / 258 ; Al-Muzzammil 881 / 197 ; Moussa et Al-Khidr 757 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 702 ; Youssouf retrouve ses parents 700 ; Adam 682 ; Luqman 669 ; Ya-Sin 663 ; Invocation d'Ibrahim 635 ; Ta-Ha 628 ; Youssouf 12:1-18 323 ; Moussa et la mer 257.
- Compte : 43 abonnés (24/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions inchangées ; aucun changement de file ni de generate.py. On mesurera la série « prophètes » + fonds La Mecque à partir de demain.
- Stock : 18 vidéos prêtes, 42 passages libres.

## 2026-11-26 (soir) — série « prophètes » avec les photos de La Mecque de Yanis
- Demande de Yanis : nouveaux thèmes = passages marquants sur les prophètes, avec une morale (champ "morale" dans passages.json, non affiché).
- FONDS : Yanis a donné ses propres photos de La Mecque (tour de l'horloge, minarets, Kaaba) et demandé de les utiliser → coran/fonds_photos/mk1-mk6.jpg (recadrées pour retirer toutes les personnes). EXCEPTION VOULUE PAR YANIS à la règle « nature sans texte » : la calligraphie de la Kaaba et de la tour fait partie du lieu, ne pas retirer ces fonds pour ça. Toujours vérifier qu'aucune personne n'est visible.
- File : c0157 Ibrahim et son fils 37:99-111 (mk5), c0158 Moussa et les magiciens 20:65-73 (mk2), c0159 Ibrahim et le feu 21:51-70 longue (mk6), c0163 Yunus 37:139-148 (mk4, Minshawi : avec Ash-Shatri la vidéo c0160 était trop courte et débordait sur 37:149-150, hors sujet → c0160 retirée de la file), c0161 La réponse de 'Issa 5:116-120 (mk3), c0162 Nouh et son fils 11:36-48 longue (mk1) — placées en tête, avant c0153-c0156.
- Demande de Yanis (« diminue les phrases ») : generate.py affiche maintenant un long verset en plusieurs écrans plus courts (coupure aux signes de pause arabes et à la ponctuation française, texte complet). Les 6 vidéos prophètes sont refaites : c0164 (ex-c0157), c0165 (ex-c0158), c0166 (ex-c0159), c0167 (ex-c0163), c0168 (ex-c0161), c0169 (ex-c0162).
- Workflow : copie coran/fonds_photos/* dans fonds/ avant génération.

## 2026-11-26 (après-midi) — analyse d'audience demandée par Yanis + changements vidéo
- Données disponibles via Metricool : vues, j'aime, commentaires, partages, durée (24 vidéos). NON disponibles (vides même en demandant chaque mesure à part) : temps moyen regardé, % jusqu'au bout, temps total regardé, sources de vues, sexe, pays, âge. À demander à Yanis (captures TikTok Analytics) ou passer le compte TikTok en « compte Entreprise » pour que Metricool les reçoive peut-être.
- Constat : la plupart des vidéos plafonnent à 630-760 vues (premier lot de diffusion de TikTok). Celles qui dépassent : sourates/passages complets longs (Nouh 1 200, Maryam 1 041, Al-Muzzammil 881, fin d'Al-Baqara 878, Al-Hashr 795).
- Taux de j'aime (j'aime / vues, signe que les gens restent) : longues ≈ 19 % en moyenne (Youssouf 12:1-18 29 %, Al-Muzzammil 22 %, Nouh 21,5 %, Maryam 15 %, Ya-Sin 12 %) contre ≈ 12 % pour les courtes (de 7 % Moussa et Al-Khidr à 18-19 % Al-Ikhlas/Falaq/Nas et Moussa et la mer).
- Récitateurs : Alafasy ≈ Ash-Shatri (pas d'écart net). Heures : 10:00 et 18:00 équivalentes.
- Changements generate.py (demandés par Yanis) : (1) titre du thème en grand dans les 3,5 premières secondes (champ "hook" de passages.json / queue.json) ; (2) plus d'écran de fin de 3 s ni de fondu au noir : la vidéo finit sur le dernier verset et repart en boucle. Testé en local puis vérifié sur c0153-c0156 générées (texte lisible, fonds nature sans texte ni personne, aucun appel ; c0154 : le fond timelapse passe au sombre vers la fin, texte toujours lisible).
- plan.py : copie "hook" dans la file ; --next / --stock ignorent un passage déjà publié (c0121 Al-Hashr et c0141 Al-Muzzammil étaient des doublons).
- Nouvelle série « ciblée » (champ "cible" dans passages.json), à mesurer : c0153 Début d'Al-Kahf 18:1-10 (vendredi), c0154 La mère de Maryam 3:35-37, c0155 An-Naba en entier (longue), c0156 Parmi Ses signes 30:20-25 ; ensuite dans passages.json : l'annonce faite à Maryam 3:42-47, Zakariya 19:1-15, parents 46:15-16. Placées en tête de la file.

## 2026-11-26 (matin) — point quotidien
- Publication : c0149 « Sourate Al-Waqi'a, versets 1 à 56 » (longue, Alafasy, 6 min 26, fond mer) programmée aujourd'hui 18:00 (longue → soir ; 18 h 2e meilleure heure Metricool), id 442688274. Vidéo vérifiée (texte lisible, fond sans texte ni personne, aucun appel). Novembre : 17/20 (cible du jour 18).
- Statuts Metricool : aucune erreur (c0131 à c0148 « publiées »). c0144 Az-Zumar, c0138, c0128 toujours absentes des stats (ne pas republier). c0130 reste en brouillon.
- Stats à jour : c0148 Al-Imran 3:190-194 (courte) 685 vues / 96 j'aime en 1 jour — meilleur départ d'une courte. Autres : Nouh 1 200 / 258 ; Al-Muzzammil 881 / 197 ; Moussa et Al-Khidr 757 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 702 ; Youssouf retrouve ses parents 700 ; Adam 682 ; Luqman 669 ; Ya-Sin 663 ; Invocation d'Ibrahim 635 ; Ta-Ha 628 ; Youssouf 12:1-18 323 ; Moussa et la mer 257.
- Compte : 43 abonnés (24/11, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions inchangées (longues complètes en tête, courtes ~650-700). Aucun changement de file ni de generate.py.
- Stock : 15 vidéos prêtes, 34 passages libres.

## 2026-11-25 (matin) — reprise après la pause
- Publication : c0148 « Méditer sur la création » (Al-Imran 3:190-194, Alafasy, courte 1 min 54) programmée aujourd'hui 10:00 (meilleure heure Metricool), id 441293093. Vidéo vérifiée (texte lisible, fond lac sans texte ni personne). Novembre : 16/20 (cible du jour 17).
- Statuts Metricool : aucune erreur (c0131 à c0147 « publiées »). c0144 Az-Zumar toujours absente des stats (ne pas republier). c0138, c0128 toujours absentes. c0130 reste en brouillon.
- Stats figées depuis le 22/11 (mêmes chiffres qu'hier) : Nouh 1 188 ; Al-Muzzammil 876 ; Moussa et Al-Khidr 756 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 699 ; Adam 678 ; Luqman 666 ; Ya-Sin 659 ; Invocation d'Ibrahim 633 ; Ta-Ha 620 ; Youssouf 12:1-18 322 ; Moussa et la mer 257.
- Compte : 42 abonnés (22/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions inchangées ; aucun changement de file ni de generate.py.
- Stock : 16 vidéos prêtes, 34 passages libres.

## 2026-11-24 (matin) — pause de 48 h en cours
- Pas de publication aujourd'hui : pause de 48 h après la disparition de c0144 (Az-Zumar 39:53-59), reprise prévue le 25/11. Novembre : 15/20 (cible du jour 16).
- Statuts Metricool : aucune erreur (c0131 à c0147 « publiées »). c0144 Az-Zumar toujours ABSENTE des stats (ne pas republier). c0138, c0128 toujours absentes. c0130 reste en brouillon.
- Nouveau dans les stats : c0147 « Le début de Ta-Ha » (22/11) 620 vues / 62 j'aime en 2 jours — bon départ pour une courte.
- Vidéos @lem7710 (vues / j'aime) : Nouh 1 188 / 257 ; Al-Muzzammil 876 / 196 ; Moussa et Al-Khidr 756 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 699 ; Adam 678 ; Luqman 666 ; Ya-Sin 659 ; Invocation d'Ibrahim 633 ; Ta-Ha 620 ; Youssouf 12:1-18 322 ; Moussa et la mer 257 ; Ash-Sharh+At-Tin 242.
- Compte : 42 abonnés (22/11, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (longues complètes en tête, courtes stables autour de 600-700 vues). Aucun changement de file ni de generate.py.
- Stock : 17 vidéos prêtes, 34 passages libres. Prochaine : c0148 Al-Imran 3:190-194.

## 2026-11-23 (matin) — vidéo disparue, pause de 48 h
- NOUVELLE vidéo absente des stats : c0144 « La miséricorde d'Allah » (Az-Zumar 39:53-59, Ash-Shatri, publiée le 18/11 10:00, id 432428067, lien TikTok présent dans Metricool) n'apparaît pas dans les stats, alors que Luqman (19/11) et Ya-Sin (20/11) y sont → traitée comme bloquée/retirée (passée inaperçue les jours précédents). NE PAS la republier.
- Règle appliquée : aucune vidéo n'était programmée dans les 48 h (rien à mettre en brouillon) ; pas de publication aujourd'hui (pause 48 h, reprise possible le 25/11). Yanis prévenu : vérifier le motif dans TikTok (Profil → ☰ → Paramètres → Statut du compte) et faire appel.
- Statuts Metricool : aucun statut d'erreur (c0131 à c0147 « publiées », c0147 Ta-Ha publiée le 22/11 avec lien TikTok, pas encore dans les stats). c0138, c0128 toujours absentes. c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : inchangées (stats arrêtées au 20/11) — Nouh 1 178 / 256 ; Al-Muzzammil 871 / 196 ; Moussa et Al-Khidr 755 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 696 ; Adam 676 ; Luqman 665 ; Ya-Sin 639 ; Invocation d'Ibrahim 633 ; Youssouf 12:1-18 319 ; Moussa et la mer 255 ; Ash-Sharh+At-Tin 242. Al-Hashr est sortie de la fenêtre de 30 jours.
- Compte : 41 abonnés (20/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées. Aucun changement de file ni de generate.py.
- Novembre : 15/20 (cible du jour 16, mais pause). Prochaine : c0148 Al-Imran 3:190-194. Stock : 17 vidéos prêtes (dont 5 récentes vérifiées c0148-c0152), 34 passages libres.

## 2026-11-22 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0146 « publiées »). Stats à jour : Ya-Sin (c0146) et Luqman (c0145) apparaissent. c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Nouh 1 178 / 256 ; Al-Muzzammil 871 / 196 ; Al-Hashr 795 ; Moussa et Al-Khidr 755 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 696 ; Adam 676 ; Luqman 665 / 65 ; Ya-Sin (longue) 639 / 76 en 1,5 jour ; Invocation d'Ibrahim 633 ; Youssouf 12:1-18 319 ; Moussa et la mer 255 ; Ash-Sharh+At-Tin 242.
- Compte : 41 abonnés (20/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (longues complètes en tête ; Ya-Sin démarre bien). Aucun changement.
- Publication : c0147 « Le début de Ta-Ha » (20:1-10 affichés, Ash-Shatri, 1 min 21, fond montagne enneigée) programmée aujourd'hui 10:00 (id 437294396), vérifiée. Novembre : 15/20 (cible du jour 15). Prochaines : c0148, c0149.
- Stock bas (2 vidéos utilisables) → 3 nouvelles générées et vérifiées (texte lisible, fonds nature sans texte ni personne, aucun appel), placées avant c0101 : c0150 Al-Imran 3:26-27 (Alafasy, 1 min 06, fond cascade), c0151 Al-Baqara 2:261-262 (Ash-Shatri, 1 min 14, fond lac brumeux), c0152 Al-Imran 3:173-174 (Alafasy, 1 min 12, fond mer).

## 2026-11-21 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0146 « publiées » ; c0146 Ya-Sin publiée le 20/11 18:00 avec lien TikTok, pas encore dans les stats). c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues) : chiffres quasi identiques à hier (stats arrêtées au 19/11) — Nouh 1 163 ; Al-Muzzammil 855 ; Al-Hashr 795 ; Moussa et Al-Khidr 746 ; Al-Ikhlas/Falaq/Nas 744 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 694 ; Adam 673 ; Invocation d'Ibrahim 633 ; Luqman 358 ; Youssouf 12:1-18 316 ; Moussa et la mer 253 ; Ash-Sharh+At-Tin 242. Maryam est sortie de la fenêtre de 30 jours.
- Compte : 41 abonnés (18/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (longues complètes en tête : Nouh, Al-Muzzammil ; récits de prophètes stables ~700). Aucun changement.
- Publication : aucune aujourd'hui. Novembre : 14/20, cible du jour = 14 (20×21/30) → quota du rythme atteint. Prochaine : c0147 Ta-Ha 20:1-8. Stock prêt : 15 vidéos (c0147-c0149 vérifiées + anciennes), 37 passages libres.

## 2026-11-20 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0145 « publiées », c0145 Luqman publiée le 19/11 10:00 avec lien TikTok). Les stats sont reparties (données jusqu'au 19/11). c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues) : Nouh 1 163 (longue) ; Maryam 1 039 (longue) ; Al-Muzzammil 855 en 3 jours (longue, 196 j'aime — 2e meilleur) ; Al-Hashr 795 ; Moussa et Al-Khidr 746 ; Al-Ikhlas/Falaq/Nas 744 ; Ibrahim et Ismaïl 709 ; Moussa à Madyan 701 ; Youssouf retrouve ses parents 694 ; Adam 673 ; Invocation d'Ibrahim 633 ; Luqman 358 (1 jour) ; Youssouf 12:1-18 316 ; Moussa et la mer 253 ; Ash-Sharh+At-Tin 242.
- Compte : 41 abonnés le 18/11 (+6 ce jour-là, contre 35 le 14/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (15 vidéos) : les longues sourates/passages complets restent en tête (Nouh, Maryam, Al-Muzzammil, aussi le plus de j'aime) ; récits de prophètes stables autour de 700. Alafasy et Ash-Shatri font jeu égal. Pas de changement d'ordre : la proportion 1 longue / 2 courtes est gardée.
- Publication : c0146 Ya-Sin 36:1-32 (longue, Alafasy, 6 min 49, fond mer) programmée aujourd'hui 18:00 (id 435156544), vérifiée (texte lisible, fond sans texte ni personne, aucun appel ; légère bande sombre en bas sur certains passages du fond, sans gêner le texte). Novembre : 14/20 (cible du jour 14). Prochaines : c0147, c0148, c0149. Stock utilisable : 3 (c0147-c0149) + anciennes non testées.

## 2026-11-19 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0144 « publiées », c0144 Az-Zumar publiée le 18/11 10:00 avec lien TikTok). Stats toujours figées au 13/11 (c0142, c0143, c0144 pas encore dans les stats, normal). c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 : chiffres identiques (Nouh 1 137 vues ; Maryam 1 039 ; Al-Hashr 791 ; Al-Ikhlas/Falaq/Nas 744 ; Moussa et Al-Khidr 732 ; Ibrahim et Ismaïl 705 ; Moussa à Madyan 701 ; Adam 668 ; Invocation d'Ibrahim 632 ; Youssouf 12:1-18 315 ; Moussa et la mer 249 ; Ash-Sharh+At-Tin 241). Fin d'Al-Baqara et Yusuf 12:83-87 sont sorties de la fenêtre de 30 jours.
- Compte : 35 abonnés (14/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées (longues complètes et récits de prophètes en tête).
- Stock : seulement 2 vidéos prêtes utilisables (c0145, c0146) → 3 nouvelles lancées avec récitateur fixé, placées avant c0101 : c0147 Ta-Ha 20:1-8 (Ash-Shatri ; la vidéo va jusqu'à 20:10, 1 min 21), c0148 Al-Imran 3:190-194 (Alafasy, 1 min 54 ; fond lac un peu clair mais texte lisible), c0149 Al-Waqi'a 56:1-56 (longue, Alafasy, fond v09, 6 min 26 — un peu plus de 6 min). Génération réussie et vérifiée.
- Publication : c0145 « Les conseils de Luqman à son fils » (31:12-19, Alafasy, 2 min 59) programmée aujourd'hui 10:00 (id 433800042), vérifiée (texte lisible, fond mer sans texte ni personne, aucun appel). Novembre : 13/20 (cible du jour 13). Prochaine : c0146 Ya-Sin (longue), puis c0147, c0148, c0149.

## 2026-11-18 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0143 « publiées », c0143 Al-Muzzammil publiée le 17/11 18:00 avec lien TikTok). Stats toujours figées au 13/11 : c0142 et c0143 pas encore dans les stats (normal). c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 : chiffres identiques (Nouh 1 137 vues ; Maryam 1 039 ; Fin d'Al-Baqara 874 ; Al-Hashr 791 ; Al-Ikhlas/Falaq/Nas 744 ; Moussa et Al-Khidr 732 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 705 ; Moussa à Madyan 701 ; Adam 668 ; Invocation d'Ibrahim 632 ; Youssouf 12:1-18 315).
- Compte : 35 abonnés (14/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées (longues complètes et récits de prophètes en tête).
- Changement de file : plus aucune vidéo prête utilisable (c0101-c0105, c0120-c0125 hors liste/non testés ; c0140 < 1 min ; c0141 = doublon de c0143) → 3 nouvelles lancées avec récitateur fixé, placées avant c0101 : c0144 Az-Zumar 39:53-59 (Ash-Shatri, 1 min 56), c0145 Luqman 31:12-19 (Alafasy, 2 min 59), c0146 Ya-Sin 36:1-32 (longue, Alafasy, fond v09, 6 min 49 — un peu plus que 6 min, images à vérifier avant publication). Génération réussie.
- Publication : c0144 « La miséricorde d'Allah » (39:53-59, Ash-Shatri, 1 min 56) programmée aujourd'hui 10:00 (id 432428067), vérifiée (texte lisible, fond ciel/montagne sans texte ni personne, aucun appel). Novembre : 12/20 (cible du jour 12). Prochaine : c0145 Luqman puis c0146 Ya-Sin (longue).

## 2026-11-17 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0142 « publiées », c0142 Youssouf retrouve ses parents publiée le 16/11 18:00 avec lien TikTok). Stats toujours arrêtées au 13/11 : c0142 pas encore dans les stats (normal tant qu'elles sont figées). c0138 et c0128 toujours ABSENTES (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 : chiffres identiques (Nouh 1 137 vues / 253 j'aime ; Maryam 1 039 ; Fin d'Al-Baqara 874 ; Al-Hashr 791 ; Al-Ikhlas/Falaq/Nas 744 ; Moussa et Al-Khidr 732 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 705 ; Moussa à Madyan 701 ; Adam 668 ; Invocation d'Ibrahim 632 ; Youssouf 12:1-18 315).
- Compte : 35 abonnés (14/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées (longues complètes et récits de prophètes en tête). Aucun changement de file.
- Publication : c0143 Sourate Al-Muzzammil en entier (73:1-20, Alafasy, longue 4 min 06) programmée aujourd'hui 18:00. Novembre : 11/20 (cible du jour 12). 12 vidéos prêtes, 43 passages libres.

## 2026-11-16 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0139 « publiées »). Stats encore arrêtées au 13/11 : c0138 Moussa au buisson ardent toujours ABSENTE (ne pas republier), c0128 Al-Insan aussi. c0130 reste en brouillon.
- Vidéos @lem7710 : quasi identiques (Nouh 1 137 vues / 253 j'aime ; Maryam 1 039 ; Fin d'Al-Baqara 874 ; Al-Hashr 791 ; Al-Ikhlas/Falaq/Nas 744 ; Moussa et Al-Khidr 732 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 705 ; Moussa à Madyan 701 ; Adam 668 ; Invocation d'Ibrahim 632 ; Youssouf 12:1-18 315).
- Compte : 35 abonnés (14/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées (longues complètes et récits de prophètes en tête). Aucun changement de file.
- Publication : fin de la pause 48 h → c0142 Youssouf retrouve ses parents (12:100-101, Ash-Shatri, 1 min 29) programmée aujourd'hui 18:00. Novembre : 10/20 (cible du jour 11). Prochaine : c0143 Al-Muzzammil (longue). 13 vidéos prêtes, 43 passages libres.

## 2026-11-15 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0139 « publiées »). Stats toujours arrêtées au 13/11 : c0138 Moussa au buisson ardent toujours ABSENTE (ne pas republier), c0128 Al-Insan aussi. c0130 reste en brouillon.
- Vidéos @lem7710 : chiffres identiques à la veille (Nouh 1 126 ; Maryam 1 039 ; Fin d'Al-Baqara 871 ; Al-Hashr 790 ; Al-Ikhlas/Falaq/Nas 744 ; Moussa et Al-Khidr 723 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 705 ; Moussa à Madyan 701 ; Adam 661 ; Invocation d'Ibrahim 632 ; Youssouf 12:1-18 313).
- Compte : 35 abonnés (12/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées. Aucun changement de file.
- Publication : aucune aujourd'hui (pause 48 h décidée le 14/11, jusqu'au 16/11 matin). Novembre : 9/20 (cible du jour 10, on reprendra demain). Prochaine : c0142 Youssouf retrouve ses parents, puis c0143 Al-Muzzammil (longue). 14 vidéos prêtes, 43 passages libres.

## 2026-11-14 (matin) — point quotidien
- ⚠️ Les stats Metricool sont reparties (données jusqu'au 13/11) : c0137 Nouh et c0139 Moussa et Al-Khidr (13/11) y sont, mais c0138 Moussa au buisson ardent (20:9-16, Ash-Shatri, publiée le 12/11 10:00, « publiée » dans Metricool avec lien TikTok) est ABSENTE alors que la vidéo du lendemain y est → possible blocage/retrait (même cas qu'Al-Insan). Par précaution : AUCUNE publication pendant 48 h (rien n'était programmé, donc rien à mettre en brouillon). Yanis prévenu (motif à vérifier dans TikTok, faire appel si besoin). Ne pas republier c0138. c0128 Al-Insan toujours absente. c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Nouh en entier (longue, 4 min 42) 1 126 / 252 en 4 jours — n°1 en vues ET meilleur taux de j'aime (22 %) ; Maryam (longue) 1 039 / 160 ; Fin d'Al-Baqara 871 / 149 ; Al-Hashr 790 / 59 ; Al-Ikhlas/Falaq/Nas 744 / 132 ; Moussa et Al-Khidr 723 / 50 (en 1 jour) ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 705 / 72 ; Moussa à Madyan 701 / 95 ; Adam 661 / 83 ; Invocation d'Ibrahim 632 / 74 ; Youssouf 12:1-18 (longue) 313 / 93.
- Compte : 35 abonnés (12/11, +3). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : les longues complètes (sourate entière ou récit complet) marchent très bien (Nouh, Maryam) → garder ~1 longue pour 2 courtes ; récits de prophètes + Alafasy/Ash-Shatri toujours devant. Aucun changement de file.
- Publication : aucune aujourd'hui (pause 48 h par précaution). Novembre : 9/20. Prochaine : c0142 Youssouf retrouve ses parents, puis c0143 Al-Muzzammil (longue). 14 vidéos prêtes, 43 passages libres.

## 2026-11-13 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0138 publiées, lien TikTok présent). c0137 Nouh (10/11) et c0138 Buisson ardent (12/11) absentes des stats, mais les stats Metricool sont toujours figées au 08/11 (aucune vidéo ni abonné après le 08/11) : pas considérées comme bloquées. c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 : chiffres identiques à la veille (Ayat al-Kursi 1 802 ; Maryam 1 036 ; Fin d'Al-Baqara 867 ; Al-Hashr 778 ; Al-Ikhlas/Falaq/Nas 741 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 704 ; Moussa à Madyan 694 ; Adam 652 ; Invocation d'Ibrahim 628 ; Youssouf 12:1-18 303).
- Compte : 32 abonnés (08/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées.
- Changement de file : après c0139, la prochaine vidéo prête était c0101 (récitateur hors liste) → 3 nouvelles lancées avec récitateur fixé, placées avant c0101 : c0140 Al-Fatiha (Ash-Shatri), c0141 Al-Muzzammil en entier 73:1-20 (longue, Alafasy), c0142 Youssouf retrouve ses parents 12:100-101 (Ash-Shatri).
- Génération c0140-c0142 réussie. Contrôle : c0142 Youssouf 12:100-101 (1 min 29) OK. c0140 Al-Fatiha ne dure que 54 s (moins d'1 minute) → mise en fin de file, à ne pas publier telle quelle. c0141 Al-Muzzammil (4 min 06) : fond cascade très blanc, texte peu lisible (surtout le long verset 20) → mise en fin de file, refaite en c0143 avec le fond v09 (vagues sombres). Ordre : c0142 puis c0143. c0143 générée et vérifiée (4 min 06, texte lisible sur fond vagues, aucun appel).
- Publication : c0139 Moussa et Al-Khidr (18:60-70, Alafasy, 2 min 30) programmée le 13/11 à 10:00 (id 426571042), vérifiée (texte lisible, fond lac brumeux sans texte ni personne, aucun appel). Novembre : 9/20.

## 2026-11-12 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0137 publiées, lien TikTok présent). c0137 Nouh (10/11 18:00) toujours absente des stats (~37 h), mais les stats Metricool semblent figées depuis le 08/11 (aucune vidéo ni abonné après le 08/11) : pas considérée comme bloquée, à revérifier demain. c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : chiffres identiques à la veille, sauf Moussa et la mer (26:60-68) désormais remontée : 240 / 49. Ayat al-Kursi 1 802 ; Maryam (longue) 1 036 ; Fin d'Al-Baqara 867 ; Al-Hashr 778 ; Al-Ikhlas/Falaq/Nas 741 ; Yusuf 12:83-87 721 ; Ibrahim et Ismaïl 704 ; Moussa à Madyan 694 ; Adam 652 ; Invocation d'Ibrahim 628 ; Youssouf 12:1-18 (longue) 303.
- Compte : 32 abonnés (08/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides.
- Conclusions : inchangées. Aucun changement de file.
- Publication : c0138 Moussa au buisson ardent (20:9-16, Ash-Shatri, 1 min 19) programmée le 12/11 à 10:00 (id 425298520). Novembre : 8/20. Stock : 11 vidéos prêtes, 46 passages libres.

## 2026-11-11 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0137 publiées). c0137 Nouh en entier (longue, 10/11 18:00) publiée, pas encore dans les stats (~13 h, normal ; à revérifier demain). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : chiffres identiques à la veille (Metricool n'a pas rafraîchi) — Ayat al-Kursi 1 802 / 127 ; Maryam (longue) 1 036 / 160 ; Fin d'Al-Baqara 867 / 149 ; Al-Hashr 778 / 59 ; Al-Ikhlas/Falaq/Nas 741 / 132 ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 704 / 72 ; Moussa à Madyan 694 / 95 ; Adam et les anges 652 / 83 ; Invocation d'Ibrahim 628 / 74 ; Youssouf 12:1-18 (longue) 303 / 93.
- Compte : 32 abonnés (08/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées. Aucun changement de file.
- Publication : aucune aujourd'hui (novembre 8/20 = cible du jour 8). Prochaine : c0138 Moussa au buisson (Ash-Shatri). 12 vidéos prêtes, 46 passages libres.

## 2026-11-10 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0136 publiées). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 802 / 127 ; Maryam (longue) 1 036 / 160 ; Fin d'Al-Baqara 867 / 149 ; Al-Hashr 778 / 59 ; Al-Ikhlas/Falaq/Nas 741 / 132 ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 704 / 72 ; Moussa à Madyan 694 / 95 (en 2 jours, Ash-Shatri — très bon départ) ; Adam et les anges 652 / 83 ; Invocation d'Ibrahim 628 / 74 ; Signes de la création 314 ; Ad-Duha 313 ; Youssouf 12:1-18 (longue) 303 / 93 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 240 / 48 ; Moussa et la mer 240 / 49.
- Compte : 32 abonnés (08/11, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées — récits de prophètes courts (Adam, Ibrahim, Moussa à Madyan) + Ash-Shatri/Alafasy démarrent bien ; les longues gardent le meilleur taux de j'aime. Aucun changement de file.
- Publication : c0137 Nouh en entier 71:1-28 (longue, Alafasy, 4 min 43) aujourd'hui 18:00 — vérifiée (texte lisible, fond ciel/forêt sans texte ni personne, aucun appel). Novembre : 7/20. 12 vidéos prêtes, 46 passages libres.

## 2026-11-09 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0136 publiées). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 800 / 127 ; Maryam (longue) 1 033 / 160 ; Fin d'Al-Baqara 866 / 149 ; Al-Hashr 771 / 59 ; Al-Ikhlas/Falaq/Nas 741 / 132 ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 704 / 72 ; Adam et les anges 649 / 83 ; Invocation d'Ibrahim 627 / 74 ; Signes de la création 314 ; Ad-Duha 313 ; Youssouf 12:1-18 (longue) 303 / 93 ; Moussa à Madyan 264 / 51 (en 1 jour) ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 240 / 48 ; Moussa et la mer 235 / 49.
- Compte : 31 abonnés (07/11, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées — Alafasy et Ash-Shatri devant, les longues gardent le meilleur taux de j'aime.
- Changement de file : la prochaine vidéo prête était c0101 (Ali Jaber, hors liste des récitateurs) → 3 nouvelles lancées avec récitateur fixé, placées avant c0101 : c0137 Nouh en entier 71:1-28 (longue, Alafasy), c0138 Moussa au buisson 20:9-16 (Ash-Shatri), c0139 Moussa et Al-Khidr 18:60-70 (Alafasy).
- Génération réussie et vérifiée (texte lisible, fonds nature sans texte ni personne, aucun appel) : c0137 4 min 43, c0138 1 min 19, c0139 2 min 31.
- Publication : aucune aujourd'hui (novembre 6/20 = cible du jour 6). Prochaine : c0137 Nouh (longue). 13 vidéos prêtes (dont 3 nouvelles), 46 passages libres.

## 2026-11-08 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0135 publiées). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 798 / 127 ; Maryam (longue) 1 032 / 160 ; Fin d'Al-Baqara 866 / 149 ; Al-Hashr 768 / 59 ; Al-Ikhlas/Falaq/Nas 740 / 132 ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 703 / 72 ; Adam et les anges 630 / 81 (en 1 jour, Alafasy — très bon départ) ; Invocation d'Ibrahim 626 / 74 ; Signes de la création 314 ; Ad-Duha 313 ; Youssouf 12:1-18 (longue) 302 / 93 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48 ; Moussa et la mer 233 / 49.
- Compte : 31 abonnés (06/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées — les récits de prophètes courts (Adam, Ibrahim) démarrent bien ; Ash-Shatri et Alafasy au même niveau ; les longues gardent le meilleur taux de j'aime. Aucun changement de file.
- Publication : c0136 Moussa à Madyan 28:22-28 (courte, Ash-Shatri, 2 min 41) aujourd'hui 10:00 — vérifiée (texte lisible, fond lac sans texte ni personne, aucun appel). Novembre : 6/20. 10 vidéos prêtes, 49 passages libres.

## 2026-11-07 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur (c0131 à c0134 publiées). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 797 / 127 ; Maryam (longue) 1 032 / 160 ; Fin d'Al-Baqara 864 / 149 ; Al-Hashr 767 / 59 ; Al-Ikhlas/Falaq/Nas 740 / 132 ; Yusuf 12:83-87 721 / 112 ; Ibrahim et Ismaïl 703 / 72 ; Invocation d'Ibrahim 624 / 74 (bon décollage, Ash-Shatri) ; Signes de la création 314 ; Ad-Duha 313 ; Youssouf 12:1-18 (longue) 300 / 92 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48 ; Moussa et la mer 232 / 49.
- Compte : 31 abonnés (05/11, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées — Ash-Shatri continue de bien marcher (3 vidéos à 620-860 vues) ; les longues gardent le meilleur taux de j'aime. Aucun changement de file.
- Publication : c0135 Adam et les anges 2:30-33 (courte, Alafasy, 1 min 50) aujourd'hui 10:00 — vérifiée (texte lisible, fond nature sans texte ni personne, aucun appel). Novembre : 5/20. Prochaine : c0136 Moussa à Madyan. 11 vidéos prêtes, 49 passages libres.

## 2026-11-06 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0133 Youssouf 12:1-18 (longue, Alafasy) maintenant dans les stats : 292 vues / 92 j'aime en ~36 h (très bon taux de j'aime). c0134 Invocation d'Ibrahim 14:35-41 (Ash-Shatri) : 201 / 24 en ~20 h. c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 797 / 127 ; Maryam (longue) 1 032 / 160 ; Fin d'Al-Baqara 863 / 149 ; Al-Hashr 765 / 59 ; Al-Ikhlas/Falaq/Nas 740 / 132 ; Yusuf 12:83-87 719 / 112 ; Ibrahim et Ismaïl 702 / 72 ; Signes de la création 314 ; Ad-Duha 313 ; Youssouf 12:1-18 (longue) 292 / 92 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48 ; Moussa et la mer 231 / 49 ; Invocation d'Ibrahim 201 / 24.
- Compte : 30 abonnés (04/11, +4). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées. Les 2 longues (Maryam, Youssouf) ont le meilleur rapport j'aime/vues (~15-30 %) → garder ~1 longue pour 2 courtes. Aucun changement de file.
- Publication : aucune aujourd'hui (novembre 4/20 = cible du jour 4). Prochaine : c0135 Al-Baqara 2:30-33. 12 vidéos prêtes, 49 passages libres.

## 2026-11-05 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0133 Youssouf 12:1-18 (longue, 04/11 18:00) publiée mais pas encore dans les stats (~13 h, normal ; à revérifier demain). c0128 Al-Insan toujours absente. c0130 reste en brouillon.
- Vidéos @lem7710 (vues / j'aime) : Ayat al-Kursi 1 796 / 127 ; Maryam (longue) 1 031 / 160 ; Fin d'Al-Baqara 863 / 149 ; Al-Hashr 764 / 59 ; Al-Ikhlas/Falaq/Nas 740 / 132 ; Yusuf 12:83-87 719 / 112 ; Ibrahim et Ismaïl 699 / 72 ; Signes de la création 313 ; Ad-Duha 313 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48 ; Moussa et la mer 231 / 49.
- Compte : 26 abonnés (03/11). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1 en j'aime). Aucun changement de file.
- Publication : c0134 L'invocation d'Ibrahim 14:35-41 (courte, Ash-Shatri, 2 min 07) aujourd'hui 10:00 — vérifiée (texte lisible ; brève transition avec un mouton derrière le texte vers 35 s, lisible ; aucune personne ni texte dans le fond, aucun appel). Novembre : 4/20. Prochaine : c0135. 12 vidéos prêtes, 49 passages libres.

## 2026-11-04 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0132 Moussa et la mer (02/11, Alafasy) publiée et présente dans les stats : 228 vues / 49 j'aime en ~36 h. c0131 Ibrahim et Ismaïl : 696 / 72 (stable). c0128 Al-Insan toujours absente (ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ayat al-Kursi 1 793 / 127 ; Maryam (longue) 1 031 / 160 ; Fin d'Al-Baqara 863 / 149 ; Al-Hashr 763 / 59 ; Al-Ikhlas/Falaq/Nas 739 / 132 ; Yusuf 12:83-87 718 / 112 ; Ibrahim et Ismaïl 696 / 72 ; Signes de la création 313 ; Ad-Duha 313 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48 ; Moussa et la mer 228 / 49 (encore jeune).
- Compte : 26 abonnés (02/11, +2). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; la longue Maryam reste n°1 en j'aime). Aucun changement de file.
- Publication : c0133 Youssouf 12:1-18 (longue, Alafasy, 6 min 06) aujourd'hui 18:00 — vidéo vérifiée (texte lisible, fond mer sans texte ni personne, aucun appel). Novembre : 3/20. Prochaine : c0134 Invocation d'Ibrahim. 13 vidéos prêtes, 49 passages libres.

## 2026-11-03 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0131 Ibrahim et Ismaïl (01/11) publiée : 696 vues / 72 j'aime en ~2 jours (bon départ, Ash-Shatri). c0132 Moussa et la mer (02/11 18h, Alafasy) publiée, pas encore dans les stats (~12 h, délai normal) → à revérifier demain. c0128 Al-Insan toujours absente (bloquée/retirée, ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ayat al-Kursi 1 792 / 127 ; Maryam (longue) 1 029 / 160 ; Fin d'Al-Baqara 861 / 148 ; Al-Hashr 763 / 59 ; Al-Ikhlas/Falaq/Nas 737 / 132 ; Yusuf 12:83-87 718 / 112 ; Ibrahim et Ismaïl 696 / 72 ; Signes de la création 313 ; Ad-Duha 313 ; Invocation de Moussa 264 ; Ash-Sharh+At-Tin 239 / 48.
- Compte : 24 abonnés (01/11, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : confirmées — Alafasy / Ash-Shatri font 700-1 000 vues, les autres ~260-310 ; la longue Maryam reste n°1 en j'aime.
- Changements : le stock suivant (c0101-c0105) utilise des récitateurs hors liste → 3 nouvelles vidéos lancées avec récitateur fixé et placées juste après c0133 : c0134 Invocation d'Ibrahim 14:35-41 (Ash-Shatri), c0135 Adam et les anges 2:30-33 (Alafasy), c0136 Moussa à Madyan 28:22-28 (Ash-Shatri). Générées et vérifiées (texte lisible, fonds nature sans texte ni personne, aucun appel) : c0134 2 min 07, c0135 1 min 50, c0136 2 min 41. Passage 12:4-6 retiré de passages.json (chevauche c0133 Youssouf 12:1-18).
- Publication : aucune aujourd'hui (novembre 2/20, cible du jour = 2). Prochaine : c0133 Youssouf 12:1-18 (longue) le 04/11.

## 2026-11-02 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0131 Ibrahim et Ismaïl (01/11) publiée : 211 vues / 18 j'aime en ~21 h, 65 s regardées au total. c0128 Al-Insan toujours absente des stats (bloquée/retirée, ne pas republier). c0130 reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ayat al-Kursi 1 792 / 127 ; Maryam (longue) 1 026 / 160 ; Fin d'Al-Baqara 859 / 148 ; Al-Hashr 759 / 59 ; Al-Ikhlas/Falaq/Nas 737 / 132 ; Yusuf 12:83-87 716 / 112 ; Ash-Sharh+At-Tin 239 / 48 ; Ibrahim et Ismaïl 211 / 18 ; Signes de la création 313 ; Ad-Duha 313 ; Invocation de Moussa 264.
- Compte : 23 abonnés (stable depuis le 24/10). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; la longue Maryam reste n°1 en j'aime). Aucun changement de file.
- Publication : c0132 Moussa et la mer qui s'ouvre 26:60-68 (Alafasy, 1 min 28), aujourd'hui 18:00 (vidéo vérifiée). Novembre : 2/20. Prochaine : c0133 Youssouf 12:1-18 (longue). 53 passages libres, 11 vidéos prêtes.

## 2026-11-01 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0128 Al-Insan (24/10) toujours absente des stats (~7,5 jours) → considérée bloquée/retirée, ne pas republier. c0130 Al-Anbiya reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 791 / 127 / 6 ; Maryam (longue) 1 021 / 160 / 0 ; Fin d'Al-Baqara 856 / 148 / 3 ; Al-Hashr 759 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 737 / 132 / 0 ; Yusuf 12:83-87 715 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 313 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 237 / 47.
- Compte : 23 abonnés (30/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1). Aucun changement de file.
- Publication : reprise de novembre — c0131 L'invocation d'Ibrahim et Ismaïl 2:127-129 (Ash-Shatri, 1 min 05), aujourd'hui 10:00 (vidéo vérifiée). Novembre : 1/20. Prochaines : c0132 puis c0133 (longue). 52 passages libres, 12 vidéos prêtes.

## 2026-10-31 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0128 Al-Insan en entier (24/10) toujours « publiée » mais absente des stats (~6,5 jours) → blocage/retrait quasi certain (Yanis prévenu le 26/10). Ne pas republier. c0130 Al-Anbiya reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 791 / 127 / 6 ; Maryam (longue) 1 018 / 160 / 0 ; Fin d'Al-Baqara 856 / 148 / 3 ; Al-Hashr 759 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 736 / 132 / 0 ; Yusuf 12:83-87 715 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 313 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 237 / 47.
- Compte : 23 abonnés (29/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1). Aucun changement de file.
- Publication : aucune (octobre complet, 20/20). Reprise demain 01/11 avec c0131 (Ibrahim, Ash-Shatri). 53 passages libres, 13 vidéos prêtes.

## 2026-10-30 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0128 Al-Insan en entier (24/10) toujours « publiée » mais absente des stats (~5,5 jours) → blocage/retrait quasi certain (Yanis prévenu le 26/10). Ne pas republier. c0130 Al-Anbiya reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 788 / 127 / 6 ; Maryam (longue) 1 018 / 160 / 0 ; Fin d'Al-Baqara 856 / 147 / 3 ; Al-Hashr 757 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 734 / 132 / 0 ; Yusuf 12:83-87 715 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 313 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 235 / 47.
- Compte : 23 abonnés (28/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1). Aucun changement de file.
- Publication : aucune (octobre complet). Reprise le 01/11 avec c0131 (Ibrahim, Ash-Shatri). 53 passages libres, 13 vidéos prêtes (dont c0131-c0133 validées).

## 2026-10-29 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0128 Al-Insan en entier (24/10) toujours « publiée » mais absente des stats (~4,5 jours) → blocage/retrait quasi certain (Yanis prévenu le 26/10). Ne pas republier. c0130 Al-Anbiya reste en brouillon.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 787 / 127 / 6 ; Maryam (longue) 1 013 / 159 / 0 ; Fin d'Al-Baqara 853 / 147 / 3 ; Al-Hashr 755 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 733 / 132 / 0 ; Yusuf 12:83-87 713 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 311 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 235 / 47.
- Compte : 23 abonnés (27/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1). Compte à l'arrêt jusqu'au 1er novembre.
- Publication : aucune (octobre complet). Reprise le 01/11 avec c0131 (Ibrahim, Ash-Shatri). 53 passages libres, 13 vidéos prêtes.

## 2026-10-28 (matin) — point quotidien
- c0128 Al-Insan en entier (24/10 18h) : toujours « publiée » dans Metricool mais absente des stats (~3,5 jours) → blocage/retrait quasi certain (Yanis prévenu le 26/10). Ne pas republier. c0130 Al-Anbiya reste en brouillon. Aucune autre vidéo en erreur.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 786 / 127 / 6 ; Maryam (longue) 1 011 / 159 / 0 ; Fin d'Al-Baqara 851 / 147 / 3 ; Al-Hashr 747 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 732 / 131 / 0 ; Yusuf 12:83-87 713 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 311 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 232 / 47 (ne bouge plus).
- Compte : 23 abonnés (26/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Alafasy / Ash-Shatri devant ; Maryam longue n°1). Toutes les vidéos plafonnent : sans publication depuis le 25/10, le compte est à l'arrêt jusqu'au 1er novembre.
- Publication : aucune (octobre complet). Reprise le 01/11 avec c0131 (Ibrahim, Ash-Shatri) puis c0132 ; la longue c0133 pas en premier. 53 passages libres, 13 vidéos prêtes (seules c0131-c0133 avec récitateurs validés).

## 2026-10-27 (matin) — point quotidien
- ⚠️ c0128 Al-Insan en entier (24/10 18h, Alafasy, longue) : toujours « publiée » dans Metricool mais ABSENTE des stats (~2,5 jours) → blocage/retrait très probable (Yanis déjà prévenu le 26/10, motif à vérifier dans TikTok). Ne pas republier. c0130 Al-Anbiya reste en brouillon (date passée, non publiée). Aucune autre vidéo en erreur.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 784 / 126 / 6 ; Maryam (longue) 1 009 / 159 / 0 ; Fin d'Al-Baqara 851 / 147 / 3 ; Al-Hashr 746 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 732 / 131 / 0 ; Yusuf 12:83-87 713 / 112 / 0 ; Signes de la création 313 / 47 ; Ad-Duha 310 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin 230 / 47 (stagne vite).
- Compte : 23 abonnés (25/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (10 vidéos) : inchangées — Alafasy / Ash-Shatri devant ; Maryam (longue) n°1 du nouveau style. Ash-Sharh démarre plus faiblement (230) : le compte a peut-être été moins poussé après Al-Insan. Prudence sur les longues : Youssouf c0133 (6 min) gardée mais pas en 1re position de novembre si Al-Insan est confirmée bloquée.
- Publication : aucune (consigne : octobre complet). 53 passages libres, 13 vidéos prêtes (dont c0131-c0133 pour début novembre).

## 2026-10-26 (matin) — point quotidien
- ⚠️ c0128 Al-Insan en entier (24/10 18h, Alafasy, longue) : « publiée » dans Metricool mais TOUJOURS absente des stats (~38 h), alors qu'Ash-Sharh publiée le lendemain y est déjà → possible blocage/retrait. Par précaution, c0130 Al-Anbiya (prévue aujourd'hui 10h) mise en BROUILLON. Yanis prévenu (motif à vérifier dans TikTok, faire appel si besoin). Ne pas republier Al-Insan.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 782 / 126 / 6 ; Maryam (longue) 1 000 / 159 / 0 ; Fin d'Al-Baqara 843 / 147 / 3 ; Al-Hashr 742 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 730 / 131 / 0 ; Yusuf 12:83-87 710 / 112 / 0 ; Signes de la création 312 / 47 ; Ad-Duha 309 / 33 ; Invocation de Moussa 264 / 35 ; Ash-Sharh + At-Tin (Ash-Shatri) 212 / 42 en ~22 h (bon taux de j'aime ~20 %).
- Compte : 23 abonnés (24/10, +2). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (10 vidéos) : inchangées — Alafasy / Ash-Shatri devant ; la longue Maryam reste n°1. Si Al-Insan est bien bloquée, surveiller les longues (Youssouf c0133 prévue début novembre).
- Publication : aucune (octobre : 19 non brouillons sur 20 après la mise en brouillon). 53 passages libres.

## 2026-10-25 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0128 Al-Insan en entier (24/10 18h, Alafasy, longue) « publiée » mais pas encore dans les stats (~13 h, délai normal comme pour Maryam) → à revérifier demain. Aujourd'hui 10h : c0129 Ash-Sharh + At-Tin (Ash-Shatri), en attente. 26/10 10h : c0130 Al-Anbiya (Alafasy), en attente.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 777 / 126 / 6 ; Maryam (longue) 992 / 159 / 0 ; Fin d'Al-Baqara 834 / 147 / 3 ; Al-Hashr 741 / 59 / 0 ; Al-Ikhlas/Falaq/Nas 723 / 131 / 0 ; Yusuf 12:83-87 709 / 112 / 0 ; Signes de la création 311 / 47 ; Ad-Duha 308 / 33 ; Invocation de Moussa 264 / 35.
- Compte : 21 abonnés (23/10, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (9 vidéos) : inchangées — Alafasy / Ash-Shatri ~700-1 000 vues contre ~260-310 pour les autres ; la longue Maryam reste n°1. Aucun changement de file (c0131-c0133 déjà en tête pour novembre).
- Publication : aucune (octobre 20/20). 53 passages libres.

## 2026-10-24 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0127 Al-Hashr 59:21-24 (23/10 10h, Alafasy) publiée ET dans les stats. Aujourd'hui 18h : c0128 Al-Insan entier (Alafasy, longue), en attente. 25 et 26/10 : en attente. Al-Qadr (Bukhatir) toujours absente (connu).
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 775 / 126 / 6 ; Maryam (longue 6 min 10) 991 / 159 / 0 ; Fin d'Al-Baqara 833 / 147 / 3 ; Al-Hashr 737 / 57 / 0 en ~1 jour ; Al-Ikhlas/Falaq/Nas 721 / 130 / 0 ; Yusuf 12:83-87 708 / 112 / 0 ; Signes de la création 309 / 47 ; Ad-Duha 308 / 33 ; Invocation de Moussa 264 / 35.
- Compte : 20 abonnés (22/10, stable). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (9 vidéos) : inchangées — Alafasy et Ash-Shatri = 700-1 000 vues, les autres récitateurs ~260-310 ; la longue Maryam reste n°1 du nouveau style. Al-Hashr fait beaucoup de vues mais moins de j'aime (~8 % contre 15-18 %).
- Changement : le stock prêt (c0101-c0105, c0120-c0125) n'utilise que des récitateurs non testés → on ne le publie pas. Pour novembre, 3 nouvelles vidéos lancées avec "reciter" fixé : c0131 Ibrahim et la Kaaba 2:127-129 (Ash-Shatri), c0132 Moussa, la mer s'ouvre 26:60-68 (Alafasy), c0133 Youssouf 12:1-18 (Alafasy, longue). Générées et vérifiées (texte lisible, fonds nature sans texte ni personne) : c0131 1 min 05, c0132 1 min 28, c0133 6 min 06. À publier en tête début novembre (avant c0101…).
- Publication : aucune (octobre 20/20). 53 passages libres.

## 2026-10-23 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0119 Maryam 19:16-40 (21/10 18h, Alafasy, LONGUE 6 min 10) bien publiée ET présente dans les stats → les longues passent avec Alafasy. c0126 Al-Ikhlas/Falaq/Nas (22/10, Ash-Shatri) publiée et dans les stats. Aujourd'hui 10h : c0127 Al-Hashr (Alafasy), en attente. 24 au 26/10 : en attente.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 768 / 126 / 6 ; Maryam (longue) 967 / 157 / 0 en ~1,5 jour ; Fin d'Al-Baqara 831 / 147 / 3 ; Yusuf 12:83-87 706 / 112 / 0 ; Al-Ikhlas/Falaq/Nas 695 / 124 / 0 en ~1 jour ; Ad-Duha 308 / 33 ; Signes de la création 307 / 46 ; Invocation de Moussa 264 / 35. Al-Qadr (Bukhatir) toujours absente (connu).
- Compte : 20 abonnés (21/10, +3). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (8 vidéos) : 1) la 1re longue (Maryam, Alafasy, 18h) fait le meilleur départ du nouveau style → les longues marchent, garder ~1 longue pour 2 courtes ; 2) Alafasy et Ash-Shatri font tous les meilleurs scores (600-970 vues, ~16-18 % de j'aime) contre ~260-310 pour les récitateurs au son retiré ; 3) Al-Baqara et les histoires de prophètes/Maryam en tête.
- Changements : dans coran/passages.json, la longue « Youssouf : le début de l'histoire » (12:1-18) remonte en 3e passage libre (avant elle était 8e, après 7 courtes d'affilée) avec "reciter": Alafasy. coran/plan.py recopie désormais le champ "reciter" d'un passage dans la file (sinon il était ignoré).
- Publication : aucune (octobre 20/20). Stock novembre toujours à refaire avec Alafasy / Ash-Shatri (voir 21/10). 56 passages libres.

## 2026-10-22 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0119 Maryam 19:16-40 (21/10 18h, Alafasy, longue — 1re longue Alafasy) « publiée » mais pas encore dans les stats (~11 h seulement, délai normal de synchro) → à revérifier demain ; si toujours absente, appliquer la règle (brouillon 48 h + prévenir Yanis). Aujourd'hui 10h : c0126 Al-Ikhlas/Falaq/Nas (Ash-Shatri), en attente. 23 au 26/10 : en attente.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 764 / 126 / 6 ; Fin d'Al-Baqara 823 / 146 / 3 ; Yaqoub et la patience (Yusuf) 703 / 111 / 0 ; Ad-Duha 307 / 33 ; Signes de la création 305 / 46 ; Invocation de Moussa 264 / 35. Al-Qadr (Bukhatir, son retiré) toujours absente (connu).
- Compte : 17 abonnés (20/10). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : inchangées (Al-Baqara et Ash-Shatri en tête, 10h > 13h). Les vues des vidéos plafonnent après 2-3 jours : la régularité (1/jour) compte plus que tout. Aucun changement de file.
- Publication : aucune (octobre 20/20). Stock novembre à refaire avec Alafasy / Ash-Shatri (voir 21/10). 56 passages libres.

## 2026-10-21 (matin) — point quotidien
- Statuts Metricool : aucune vidéo en erreur. c0118 Al-Qadr + Al-Bayyina (20/10 10h, Bukhatir) « publiée » mais absente des stats ~24 h après → cohérent avec le son retiré déjà signalé par Yanis (Bukhatir déjà retiré de config.json) ; pas de mise en brouillon (situation connue, même cas que c0036/c0039). Aujourd'hui 18h : Maryam 19:16-40 (Alafasy, longue), en attente normale. 22 au 26/10 : en attente.
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 757 / 126 / 6 ; Fin d'Al-Baqara 806 / 146 / 3 ; Yaqoub et la patience (Yusuf) 696 / 110 / 0 ; Ad-Duha 307 / 33 / 0 ; Signes de la création 305 / 46 / 0 ; Invocation de Moussa 264 / 35 / 0.
- Compte : 17 abonnés (19/10, +1). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions (6 vidéos, sans rétention) : inchangées — Al-Baqara et Ash-Shatri en tête, 10h > 13h. Toujours aucune longue mesurable (1re test ce soir avec Maryam). Aucun changement de file aujourd'hui.
- Attention novembre : le stock « prêt » c0120 à c0124 (Minshawi, Ayyoub, Fares Abbad, Al-Juhany) a été remplacé par c0126-c0130 ; ne pas les publier (récitateurs non testés), pareil pour c0101/c0103/c0105 (hors liste), c0104 et c0125.
- Publication : aucune (octobre 20/20). 56 passages libres.

## 2026-10-20 (après-midi) — son retiré sur la vidéo Bukhatir
- Yanis : le SON de la vidéo du 20/10 10h (c0118, Al-Qadr + Al-Bayyina, Salah Bukhatir) a été RETIRÉ par TikTok. → Salah Bukhatir retiré de config.json (NE PAS LE REMETTRE).
- Bilan son : OK sur TikTok = Mishary Alafasy, Abu Bakr Ash-Shatri. Son retiré = Maher, Dossari, Qatami, Ar-Rifai, Bukhatir. Jamais testés = Minshawi, Ayyoub, Fares Abbad, Al-Juhany, Al-Ajamy.
- Par prudence, les 5 vidéos programmées du 22 au 26/10 (qui utilisaient des récitateurs jamais testés) sont refaites avec Alafasy / Ash-Shatri : c0126 (22/10, Ash-Shatri), c0127 (23/10, Alafasy), c0128 (24/10 18h, Alafasy, longue 5 min 17), c0129 (25/10, Ash-Shatri), c0130 (26/10, Alafasy). Mêmes dates, mêmes passages, remplacées dans Metricool. Maryam du 21/10 (Alafasy) inchangée.
- Stock c0104 (Al-Juhany) et c0125 (Al-Ajamy) : récitateurs non testés, à refaire avec Alafasy / Ash-Shatri avant publication en novembre.

## 2026-10-20 (matin) — point quotidien
- Aucune vidéo bloquée ni en erreur. c0117 Yusuf 12:83-87 (19/10, Ash-Shatri) bien publiée. Aujourd'hui 10h : Al-Qadr + Al-Bayyina (Bukhatir), en attente normale. Programmées jusqu'au 26/10 : toutes « en attente ».
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Ayat al-Kursi 1 754 / 126 / 6 ; Fin d'Al-Baqara 802 / 146 / 3 ; Yaqoub et la patience (Yusuf) 637 / 102 / 0 (en 1 jour) ; Ad-Duha 307 / 33 ; Signes de la création 305 / 46 ; Invocation de Moussa 264 / 35. La mère de Moussa et Al-Mulk entier toujours absentes (déjà connues).
- Compte : 16 abonnés (18/10). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions prudentes (6 vidéos) : Al-Baqara reste le thème le plus fort ; Ash-Shatri fait les 2 meilleurs départs du nouveau style (802 et 637 vues, ~16-18 % de j'aime). Les vidéos à 10h marchent mieux que celles de 13h. Pas encore de longue mesurable.
- Changement : dans coran/passages.json, 2:127-129 (Ibrahim et la Kaaba) passe en tête des passages libres et 2:30-33 (Adam et les anges) remonte en 3e. Pour novembre, préférer Ash-Shatri (Abu_Bakr_Ash-Shaatree_128kbps) en "reciter" sur ces nouvelles entrées.
- Publication : aucune (octobre 20/20, vidéo déjà prévue aujourd'hui). Stock prêt : c0101, c0103, c0104, c0105, c0125 ; 56 passages libres.

## 2026-10-19 (matin) — point quotidien
- Aucune vidéo bloquée ni en erreur. c0116 « La fin d'Al-Baqara » (18/10 10h, Ash-Shatri) bien publiée et présente dans les stats. Aujourd'hui 10h : c0117 Yusuf 12:83-87 (en attente, normal). Programmées ensuite jusqu'au 26/10 : toutes « en attente ».
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime / partages) : Fin d'Al-Baqara 736 / 143 / 2 (en moins d'1 jour, meilleur départ du nouveau style) ; Ad-Duha 307 / 33 / 0 ; Les signes de la création 302 / 46 / 0 ; L'invocation de Moussa 264 / 35 / 0 ; Ayat al-Kursi 1 752 / 126 / 6.
- Compte : 16 abonnés (17/10). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Premières tendances (prudence, 5 vidéos, pas de données de rétention) : les passages d'Al-Baqara marchent le mieux (Ayat al-Kursi, fin d'Al-Baqara, et déjà 2:286 avant le 14/10) ; Ash-Shatri démarre bien. Aucune vidéo longue mesurable (Al-Mulk disparue). Pas de changement de format (validé par Yanis). Aucun changement de file aujourd'hui (tout est programmé jusqu'au 26/10).
- À FAIRE le 1er novembre : le stock c0101 (Ali Jaber), c0103 (Khalid Al-Qahtani), c0105 (Akram Al-Alaqimy) utilise des récitateurs absents de la liste coran/config.json → ne pas les publier tels quels ; les refaire avec un récitateur de la liste (de préférence Ash-Shatri ou Alafasy) ou passer à c0104 / c0125. Penser à faire passer un passage d'Al-Baqara libre (2:127-129, 2:30-33, 2:261-262) plus tôt.
- Publication : aucune (octobre 20/20, vidéo déjà prévue aujourd'hui). Stock prêt : c0101, c0103, c0104, c0105, c0125 ; 56 passages libres.

## 2026-10-18 (matin) — point quotidien
- Aucune vidéo nouvelle bloquée ni en erreur. Toutes les vidéos programmées du 18 au 26/10 (c0116 à c0124) sont « en attente » normalement ; 1re aujourd'hui à 10h (fin d'Al-Baqara, Ash-Shatri).
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ad-Duha 307 / 33 ; L'invocation de Moussa 264 / 35 ; Les signes de la création 301 / 46 ; Ayat al-Kursi 1 752 / 126 / 6 partages. c0036 et c0039 toujours absentes (déjà connues, son retiré).
- Compte : 15 abonnés (dernier chiffre, 16/10). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : pas encore assez de données (aucune vidéo publiée depuis le 15/10). Aucun changement.
- Publication : aucune (octobre 20/20, vidéo déjà prévue aujourd'hui). Stock prêt : c0101, c0103, c0104, c0105, c0125 ; 56 passages libres.

## 2026-10-17 (nuit) — style validé par Yanis
- Yanis a vu l'extrait de c0116 et valide le style actuel : « c'est parfait, reste comme ça ». NE PAS changer le format des vidéos (début direct, sans intro, sans blanc, fond nature, texte arabe + traduction) sans qu'il le demande.

## 2026-10-17 (nuit) — demandes de Yanis : début direct, sans coupure, son non retiré
- Yanis : le SON a été RETIRÉ par TikTok (droits d'auteur) sur 4 vidéos, celles de Maher Al-Muaiqly, Yasser Ad-Dossari, Nasser Al-Qatami et Hani Ar-Rifai. Les vidéos Mishary Alafasy n'ont pas eu de problème. → Ces 4 récitateurs sont retirés de config.json (NE JAMAIS LES REMETTRE). Les 2 vidéos « disparues » des stats (c0036 Dossari, c0039 Maher) sont sans doute celles au son retiré, pas des vidéos bloquées.
- generate.py : plus d'intro de 3,2 s (la récitation commence à 0 s, texte du verset dès la 1re image) ; micro-fondus de 20 ms entre versets (pas de clic) ; les longs blancs à l'intérieur d'un verset (pauses de 3 à 6 s chez certains récitateurs) sont réduits à 0,5 s ; écran de fin 3 s.
- Les 9 vidéos programmées du 18 au 26/10 sont refaites (c0116 à c0124) et remplacées dans Metricool (mêmes dates). c0102 (Ar-Rifai) retirée du stock, remplacée par c0125 (Al-Ghashiya, Ahmed Al-Ajamy). c0101 recoupée pour démarrer sans blanc.
- À surveiller : si le son d'une nouvelle vidéo est retiré, noter le récitateur ici et le retirer de config.json.

## 2026-10-17 (soir) — reprise demandée par Yanis
- Yanis veut continuer à publier. Les 9 vidéos en brouillon sont reprogrammées à 1 par jour du 18 au 26/10 (courtes à 10h, longues Maryam 21/10 et Al-Insan 24/10 à 18h). Ce ne sont pas de nouvelles publications : elles faisaient déjà partie du quota d'octobre.
- IMPORTANT pour la tâche quotidienne : NE PAS remettre ces vidéos en brouillon à cause de c0036 / c0039 (déjà connues, décision de Yanis). La règle des 48 h ne s'applique que si une NOUVELLE vidéo disparaît ou passe en erreur.
- Rien d'autre à programmer en octobre. Reprise normale le 1er novembre (stock c0101 à c0105).

## 2026-10-17 (matin) — 2e vidéo disparue (Al-Mulk longue), pause de 48 h
- c0039 « Sourate Al-Mulk en entier » (vidéo longue, 15/10 18h) : « publiée » dans Metricool mais absente des stats TikTok ~39 h après, alors que la vidéo de 13h le même jour y est → traitée comme bloquée/retirée. c0036 « La mère de Moussa » toujours absente.
- Règle appliquée : les 3 vidéos du 18/10 (10h, 13h, 18h) mises en BROUILLON dans Metricool. Plus aucune vidéo programmée en octobre (quota 20/20 de toute façon).
- Piste : les 2 vidéos disparues font partie de la même série refaite le 14/10 ; possible problème de droits sur la récitation (Yasser Ad-Dossari, Maher Al-Muaiqly) ou blocage des vidéos longues. Motif à lire par Yanis dans TikTok (Statut du compte).
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ad-Duha 307 / 33 ; L'invocation de Moussa 264 / 35 ; Les signes de la création 299 / 46. Ayat al-Kursi (rétablie ?) 1 742 / 126 / 6 partages.
- Compte : 15 abonnés (15/10, +3). Temps moyen regardé, % jusqu'au bout, sexe, pays : toujours vides dans Metricool.
- Conclusions : pas encore assez de données (3 vidéos du nouveau style avec des vues, aucune longue mesurable). Aucun changement de passages ni de generate.py.
- Publication : aucune (octobre 20/20). Stock prêt : c0101 à c0105.

## 2026-10-16 (matin) — vidéo disparue, pause de 48 h
- c0036 « La mère de Moussa » (14/10 18h) : « publiée » dans Metricool mais toujours absente des stats TikTok 36 h après, alors que les vidéos suivantes (15/10 10h et 13h) y sont → traitée comme bloquée/retirée.
- Règle appliquée : les 6 vidéos prévues dans les 48 h (16/10 10h, 13h, 18h ; 17/10 10h, 13h, 18h) sont mises en BROUILLON dans Metricool. Restent programmées : 18/10 10h, 13h, 18h. Yanis doit vérifier le motif dans TikTok (Profil → ☰ → Paramètres → Statut du compte) et faire appel.
- Surprise : c0018 Ayat al-Kursi (bloquée le 14/10) réapparaît dans les stats avec 1 737 vues, 125 j'aime, 6 partages → peut-être rétablie après appel (à confirmer par Yanis).
- Vidéos @lem7710 depuis le 14/10 (vues / j'aime) : Ad-Duha 303 / 33 ; L'invocation de Moussa 264 / 35 ; Les signes de la création 242 / 37 ; Al-Mulk en entier (15/10 18h) pas encore dans les stats.
- Compte : abonnés non fournis aujourd'hui (dernier chiffre : 12 le 14/10, +4). Temps moyen regardé, % jusqu'au bout, sexe et pays : toujours vides dans Metricool.
- Conclusions : pas encore assez de données (3 vidéos du nouveau style avec des vues, aucune longue mesurée). Aucun changement de passages ni de generate.py.
- Publication : aucune (octobre 20/20).

## 2026-10-15 (matin) — point quotidien
- Publication : aucune ajoutée (octobre 20/20 utilisé, semaine test déjà programmée jusqu'au 18/10).
- Vidéos @lem7710 depuis le 14/10 : c0035 Ad-Duha (11h30) = 87 vues, 10 j'aime, 0 partage (moins d'un jour). c0036 La mère de Moussa (18h) : « publiée » dans Metricool mais pas encore dans les stats (probablement mise à jour pas encore faite) → à revérifier demain ; si toujours absente, la traiter comme bloquée.
- c0018 Ayat al-Kursi : toujours absente des stats (bloquée le 14/10).
- Repère (vidéos d'avant le 14/10, ancien style avec #pourtoi) : Al-Baqara 286 = 1 892 vues, Ar-Rahman = 1 142, Al-Mulk 1-4 = 1 037.
- Compte : 8 abonnés (13/10). Temps moyen regardé, % jusqu'au bout, sources de vues et audience (sexe, pays) : non fournis par Metricool (vides) — sans doute parce que le compte TikTok n'est pas en « compte professionnel ».
- Conclusions : pas encore assez de données. Aucun changement.

## 2026-10-14 (11h) — vidéo bloquée par TikTok
- c0018 (Ayat al-Kursi, Maher Al-Muaiqly, 10h) publiée puis retirée par TikTok : « violation des règles » (motif exact pas encore connu ; Yanis doit regarder « Statut du compte » et faire appel).
- Corrections appliquées (règles « For You » de TikTok) : plus aucun appel à s'abonner/liker/partager dans la vidéo (intro, bandeau, écran de fin) ni dans la légende ; légende sobre (sourate + versets + récitateur + traducteur, 3 hashtags, sans #pourtoi) ; écran de fin « سبحان الله وبحمده » + crédits.
- Les 14 vidéos de la semaine ont été refaites (c0035 à c0048) et reprogrammées aux mêmes heures.
- Si le motif est « propriété intellectuelle » (son de la récitation), il faudra changer de source audio / récitateurs.

## 2026-10-14 — semaine test à 3 vidéos par jour
- Demande de Yanis : tester 3 vidéos/jour pendant une semaine ; s'il est satisfait, il prendra l'abonnement Metricool payant.
- Quota gratuit : 6 publications déjà faites en octobre → 14 restantes, toutes programmées du 14 au 18/10 (10h, 13h, 18h). Le quota d'octobre est donc atteint (20/20) : plus aucune publication possible jusqu'au 1er novembre sans abonnement.
- 4 vidéos longues dans la semaine (Al-Mulk, Maryam 16-40, Al-Insan : 5 à 6 min) le soir à 18h → comparer leurs vues et leur temps regardé aux courtes.
- Récitateurs : 12 voix douces (As-Sudais et Ash-Shuraym retirés). Fonds : 12 vidéos de nature.

## 2026-10-14 — point de départ
- Le compte TikTok relié à Metricool passe de @quiz.ou.pas à @lem7710 (compte Coran). Les quiz sont arrêtés.
- Première vidéo programmée : c0018, Ayat al-Kursi (2:255-257), récitation Maher Al-Muaiqly, le 14/10 à 10h.
- Quota Metricool gratuit : 20 publications/mois au total ; 5 déjà utilisées en octobre (sur l'ancien compte) avant celle-ci.
