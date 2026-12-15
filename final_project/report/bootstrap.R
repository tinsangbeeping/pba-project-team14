# Optional full refresh. The report reads the committed 999 paired cluster draws.
source("analysis.R",encoding="UTF-8")
set.seed(1407)
group <- match(d$door_group,unique(d$door_group))
G <- max(group)
B <- 999
Y <- log(d$price_per_ping_10k_ntd)
Z <- cbind(x,Y)
result <- matrix(NA_real_,B,4,dimnames=list(NULL,c("roof_log","mrt_log","metres","size_log")))
for(i in seq_len(B)){
  weights <- tabulate(sample.int(G,G,replace=TRUE),nbins=G)[group]
  keep <- weights>0
  gram <- crossprod(Z[keep,]*sqrt(weights[keep]))
  k <- ncol(gram)
  b <- solve(gram[-k,-k],gram[-k,k])
  result[i,] <- c(b["roof"],b["mrt"],100*b["roof"]/b["mrt"],b["roof_size"])
  if (i%%100==0) message(i)
}
stopifnot(all(is.finite(result)),all(result[,"mrt_log"]>0))
write.csv(result,"figures/door_draws.csv",row.names=FALSE)
