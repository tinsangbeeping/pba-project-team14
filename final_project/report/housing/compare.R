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
tests <- rbind(overlooked=wald(M5,Conventional), management_interactions=wald(M6,M5))
print(tests)
stopifnot(max(abs(tests[,"F"]-c(60.512709,1.740012)))<1e-4)
print(with(d,table(kind,org)))
print(read.csv(file.path(housing,"gains.csv")))
