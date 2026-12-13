# skat_skato.R — sensitivity template; requires exome data, not run by this paper
# install.packages("SKAT"); library(SKAT)
#
# Inputs:
#   y: case/control vector (1/0)
#   covariates: data frame (PCs, batch, sex, age, ...)
#   X: matrix of rare-variant genotypes for gene SCN10A (0/1/2; harmonised)
#
# obj <- SKAT_Null_Model(y ~ ., data = covariates, out_type = "D")
# weights <- function(maf) dbeta(maf, 1, 25)   # SKAT default rare-variant weight
#
# burden  <- SKAT(X, obj, method = "burden", weights = weights)
# skat    <- SKAT(X, obj, method = "SKAT",   weights = weights)
# skato   <- SKAT(X, obj, method = "SKATO",  weights = weights)
#
# Report per-gene p-values with genome-wide correction. Compare burden vs SKAT
# vs SKAT-O; SKAT-O is recommended when effect directions are unknown.
# We do not provide numeric SKAT/SKAT-O results here because exome data are
# not available in this computational package.
