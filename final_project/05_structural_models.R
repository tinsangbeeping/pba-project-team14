# Exploratory structural and regional valuation models, using real snapshot data.
# Run 04_prepare_structural.R first.
out <- "final_project/output"
d <- read.csv(file.path(out,"structural_transactions.csv"),fileEncoding="UTF-8",stringsAsFactors=FALSE)
d$building_type <- factor(d$building_type,levels=c("Walk-up apartment","Mid-rise with elevator","High-rise (11+ floors)"))
d$district <- factor(enc2utf8(d$district))
# Refit baseline on same complete-case sample. Explicit residential-use and comparable parking convention.
v <- c("log_price","log_area","building_type","district","log_floor","rooms","bathrooms")
z <- droplevels(d[which(d$residential_use==1 & d$parking_included==0 & complete.cases(d[v])),])
stopifnot(nrow(z)>0,nlevels(z$building_type)==3)
forms <- list(M3_matched=log_price~building_type+district+log_area,
 M4_floor=log_price~building_type+district+log_area+log_floor,
 M5_layout=log_price~building_type+district+log_area+log_floor+rooms+bathrooms)
fits <- lapply(forms,lm,data=z)
check <- function(m) stopifnot(m$rank==length(coef(m)),df.residual(m)>0)
invisible(lapply(fits,check))
coef_table <- function(m,label) {
 c <- summary(m)$coefficients
 data.frame(model=label,term=rownames(c),estimate=c[,1],se=c[,2],p=c[,4],row.names=NULL)
}
tab <- do.call(rbind,Map(coef_table,fits,names(fits)))
write.csv(tab,file.path(out,"structural_coefficients.csv"),row.names=FALSE,fileEncoding="UTF-8")
# Predefined broad geography: north/east/south/central-west; not inferred preferences.
# Test ONE feature (floor) across regions, avoid full type x district expansion.
groups <- list(north=c("北投區","士林區"),east=c("內湖區","南港區"),south=c("文山區","萬華區"),central=c("中山區","中正區","大安區","信義區","大同區","松山區"))
z$region <- NA_character_
for(g in names(groups)) z$region[enc2utf8(as.character(z$district)) %in% groups[[g]]] <- g
z$region <- factor(z$region,levels=names(groups))
stopifnot(!anyNA(z$region))
support <- do.call(rbind,lapply(split(z,z$region),function(a)data.frame(n=nrow(a),distinct_floor=length(unique(a$log_floor)),distinct_building_candidates=length(unique(a$group_candidate)))))
write.csv(support,file.path(out,"regional_support.csv"))
# District FE absorb region main effects. Explicit interaction contrasts avoid redundant columns.
for(g in names(groups)[-1]) z[[paste0("floor_",g)]] <- z$log_floor*as.integer(z$region==g)
if(all(support$n>=20 & support$distinct_floor>=3 & support$distinct_building_candidates>=10)){
 f <- lm(log_price~building_type+district+log_area+log_floor+rooms+bathrooms+floor_east+floor_south+floor_central,data=z)
 if(f$rank==length(coef(f)) && df.residual(f)>0){
  write.csv(coef_table(f,"M6_region_floor"),file.path(out,"regional_coefficients.csv"),row.names=FALSE)
  # Classical exploratory nested F-test; not cluster-robust.
  write.csv(anova(fits$M5_layout,f),file.path(out,"regional_interaction_test.csv"))
 } else message("Regional model rank deficient; not reported.")
} else message("Regional support threshold not met; no interaction estimate.")
# Candidate-address grouped CV; not verified building groups. Identical splits.
# Hold out complete candidate groups and reject splits with absent factor levels or rank deficiency.
set.seed(2026)
ids <- unique(z$group_candidate)
stopifnot(length(ids)>=5)
err <- matrix(NA_real_,nrow(z),length(forms))
fold <- setNames(sample(rep(1:5,length.out=length(ids))),ids)
k <- unname(fold[z$group_candidate])
for(i in 1:5){
 tr <- z[k!=i,]; te <- z[k==i,]
 for(j in seq_along(forms)){
  m <- lm(forms[[j]],data=tr)
  p <- tryCatch(if(m$rank==length(coef(m))) predict(m,newdata=te) else rep(NA_real_,nrow(te)),error=function(e)rep(NA_real_,nrow(te)))
  err[k==i,j] <- te$log_price-p
 }
}
cv <- data.frame(model=names(forms),n=nrow(z),r2=vapply(fits,function(m)summary(m)$r.squared,numeric(1)),heldout_n=colSums(is.finite(err)),rmse=vapply(seq_along(forms),function(j)if(all(is.finite(err[,j])))sqrt(mean(err[,j]^2)) else NA_real_,numeric(1)))
write.csv(cv,file.path(out,"structural_model_comparison.csv"),row.names=FALSE)
print(cv)
cat("Original 2026 rows:",nrow(d),"Common residential/non-parking-inclusive complete sample:",nrow(z),"\n")
