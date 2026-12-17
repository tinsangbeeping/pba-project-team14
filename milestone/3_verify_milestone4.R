# Milestone 4 supporting audit and held-out prediction check.
# Run from repository root after Rscript milestone/1_prepare_data.R.
s <- read.csv("data/processed/taipei_residential_sales.csv", fileEncoding="UTF-8")
d <- subset(s, year == 2026 & building_group %in% c("Walk-up apartment","High-rise (11+ floors)") &
 is.finite(price_per_ping_10k_ntd) & price_per_ping_10k_ntd > 0 &
 is.finite(FAREA) & FAREA > 0 & !is.na(DISTRICT) & nzchar(DISTRICT))
d$building_group <- factor(d$building_group, levels=c("Walk-up apartment","High-rise (11+ floors)"))
d$DISTRICT <- factor(d$DISTRICT)
d$y <- log(d$price_per_ping_10k_ntd)
d$area <- log(d$FAREA)
stopifnot(nrow(s)==485, nrow(d)==247, sum(d$building_group=="High-rise (11+ floors)")==158)
stopifnot(!anyDuplicated(d), !anyDuplicated(d[c("DISTRICT","LOCATION","SDATE","TPRICE","FAREA")]))
print(table(d$building_group,d$UPNOTE,useNA="ifany"))
print(table(d$PBUILD,useNA="ifany"))
print(range(d$SDATE))
forms <- list(y~building_group,y~building_group+DISTRICT,y~building_group+DISTRICT+area)
gap <- function(z) 100*expm1(coef(lm(forms[[3]],data=z))[2])
subsets <- list(all=d,parking_excluded=subset(d,UPNOTE=="否"),residential_only=subset(d,PBUILD=="住家用"),both=subset(d,UPNOTE=="否"&PBUILD=="住家用"))
print(do.call(rbind,lapply(subsets,function(z)c(N=nrow(z),gap=gap(z)))))
# Stratify by district; random permutation and balanced allocation within each district
# ensure each training fold contains every district for this snapshot.
set.seed(2026)
errors <- list()
for (r in 1:20) {
 fold <- integer(nrow(d))
 for (district in levels(d$DISTRICT)) {
   ix <- which(d$DISTRICT==district)
   ix <- ix[sample.int(length(ix))]
   fold[ix] <- rep(sample.int(5),length.out=length(ix))
 }
 for (k in 1:5) {
   tr <- d[fold!=k,]; te <- d[fold==k,]
   stopifnot(all(table(tr$DISTRICT)>0),all(table(tr$building_group)>0))
   for (j in seq_along(forms)) {
     m <- lm(forms[[j]],data=tr)
     p <- predict(m,newdata=te)
     stopifnot(all(is.finite(p)),m$rank==length(coef(m)))
     errors[[length(errors)+1L]] <- data.frame(model=j,error=te$y-p)
   }
 }
}
e <- do.call(rbind,errors)
stopifnot(all(table(e$model)==20*nrow(d)))
print(do.call(rbind,lapply(split(e$error,e$model),function(x)c(RMSE=sqrt(mean(x^2)),MAE=mean(abs(x))))))
