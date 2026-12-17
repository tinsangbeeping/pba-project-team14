# Run from the repository root after opening the project.
source("final_project/report/pba.R", encoding="UTF-8")
housing <- file.path(out, "..", "report", "housing")
Conventional <- update(M2, . ~ . + mrt + top + kind:top)
Services <- update(Conventional, . ~ . + evening + fixed + org + kind:evening)
M6 <- update(M5, . ~ . + org:evening + org:fixed)
comparisons <- list(Conventional=Conventional, Services=Services, M5=M5, M6=M6)
validation <- t(vapply(comparisons, cv, numeric(4)))
print(validation)
expected <- read.csv(file.path(housing,"models.csv"))
stopifnot(all(rownames(validation)==expected$model),
          max(abs(validation[,2:4]-as.matrix(expected[,3:5])))<1e-5)
# Clustered Wald F for terms newly introduced in each full specification.
wald <- function(full, reduced) {
  x <- model.matrix(full)
  stopifnot(identical(rownames(x),rownames(model.matrix(reduced))))
  terms <- setdiff(colnames(x), colnames(model.matrix(reduced)))
  q <- length(terms)
  u <- rowsum(x * residuals(full),group,reorder=FALSE)
  v <- crossprod(u %*% solve(crossprod(x))) * G/(G-1) * (nrow(x)-1)/(nrow(x)-ncol(x))
  a <- coef(full)[terms]
  Fstat <- drop(crossprod(a,solve(v[terms,terms,drop=FALSE],a)))/q
  c(df=q,F=Fstat,p=pf(Fstat,q,G-1,lower.tail=FALSE))
}
# Test the same four groups as compare.py. The services test keeps extensions.
no_services <- update(M5, . ~ . - evening - fixed - org - kind:evening)
tests <- rbind(all_overlooked=wald(M5,Conventional), services=wald(M5,no_services),
               extensions=wald(M5,Services), management_interactions=wald(M6,M5))
print(tests)
reference <- read.csv(file.path(housing,"tests.csv"),check.names=FALSE)
stopifnot(identical(rownames(tests),reference$terms),
          all(tests[,"df"]==reference$df1), all(G-1==reference$df2),
          max(abs(tests[,"F"]-reference$F))<1e-5,
          max(abs(log(tests[,"p"])-log(reference$p)))<1e-4)
print(with(d,table(kind,org)))
# Compare paired point gains. Percentile endpoints come from the Python bootstrap.
gains <- read.csv(file.path(housing,"gains.csv"))
delta <- validation[gains$baseline,"RMSE"]-validation[gains$extended,"RMSE"]
stopifnot(max(abs(delta-gains$RMSE_reduction))<1e-5)
print(gains)
message("PASS: model metrics, four clustered tests and four RMSE differences")
