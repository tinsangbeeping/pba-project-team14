# Run after pba.R. Independent check via the OLS influence weights for three terms.
stopifnot(identical(X,model.matrix(M5)),nrow(X)==length(group))
wanted <- c("roof","mrt","size:roof")
ordinary <- coef(summary(M5))[wanted,"Std. Error"]
# residualize each predictor against all the others (Frisch-Waugh-Lovell).
# The coefficient's sensitivity to y_i is r_i / sum(r^2).
check <- vapply(wanted,function(term){
  j <- match(term,colnames(X))
  r <- lm.fit(X[,-j,drop=FALSE], X[,j])$residuals
  influence <- r*residuals(M5)/sum(r^2)
  by_address <- rowsum(matrix(influence,ncol=1),group)
  correction <- G/(G-1)*(nobs(M5)-1)/df.residual(M5)
  sqrt(correction*sum(by_address^2))
}, numeric(1))
stopifnot(max(abs(check-inference[wanted,"cluster_SE"])) < 1e-9)
comparison <- data.frame(estimate=coef(M5)[wanted],ordinary_SE=ordinary,
                         clustered_SE=check,ratio=check/ordinary)
print(comparison)
print(sum(table(group)>1))
print(confint(M5,"size:roof"))
print(inference["size:roof",])
