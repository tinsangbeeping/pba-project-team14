# Open the project .Rproj, then source("final_project/report/pba.R", encoding="UTF-8")
# Base R only. No network, raw files or Python required.
folder <- if (file.exists("final_project/output/garbage_sales.csv.gz")) "final_project" else if(file.exists("output/garbage_sales.csv.gz")) "." else ".."
out <- file.path(folder,"output")
read_result <- function(f) read.csv(file.path(out,f),encoding="UTF-8",check.names=FALSE)
sales <- read.csv(gzfile(file.path(out,"garbage_sales.csv.gz")),encoding="UTF-8")
d <- subset(sales, common_sample)
group <- match(d$door_group,unique(d$door_group))
G <- max(group)
stopifnot(nrow(sales)==70168,nrow(d)==55975,G==27455,!anyNA(d$door_group))
# 1. One transaction per row. No mention is not proof of absence.
w <- subset(d,building_type=="Walk-up apartment" & top_floor==1)
w$size_band <- cut(w$floor_area_ping,c(0,20,25,30,35,Inf),right=FALSE)
w$disclosure <- factor(as.integer(w$rooftop_note),0:1,c("No mention","Mention"))
counts <- with(w,table(size_band,disclosure))
medians <- with(w,tapply(price_per_ping_10k_ntd,list(size_band,disclosure),median))
stopifnot(nrow(w)==4555,sum(counts[,2])==2344)
print(counts)
print(round(medians,2))
if(interactive()){
  matplot(1:5,medians,type="b",pch=c(1,16),col=c("#B44B25","#007567"),
          xaxt="n",xlab="Recorded area (ping)",ylab="Median price (NT$10,000 per ping)")
  graphics::axis(1,1:5,levels(w$size_band))
  legend("topright",colnames(medians),pch=c(1,16),col=c("#B44B25","#007567"),bty="n")
}
# 2. Walk-ups are the reference group. Distances increase by 1 per 100 m closer.
d <- transform(d,kind=relevel(factor(building_type),"Walk-up apartment"),
               size=log(floor_area_ping/30),mrt=-mrt_distance_m/100,
               evening=-evening_distance_m/100,fixed=-dropoff_m/100,
               org=as.integer(management_org=="\u6709"),roof=as.integer(rooftop_note),
               top=as.integer(top_floor),other=as.integer(other_extension_note),
               balcony=as.integer(balcony_extension_note))
M1 <- lm(log(price_per_ping_10k_ntd) ~ kind,data=d,na.action=na.fail)
M2 <- update(M1,. ~ . + size + age_years + relative_floor + factor(district) + factor(sale_quarter))
M3 <- update(M2,. ~ . + mrt + evening + fixed + org)
M4 <- update(M3,. ~ . + top + roof + other + balcony)
M5 <- update(M4,. ~ . + kind:evening + kind:top + kind:roof + size:roof)
fits <- list(M1=M1,M2=M2,M3=M3,M4=M4,M5=M5)
# 3. Same 5 x 5 address partitions as step 17. Only fold IDs are imported.
ids <- readLines(file.path(out,"door_folds.txt"))
stopifnot(length(ids)==G,all(grepl("^[1-5]{5}$",ids)))
folds <- sapply(1:5,function(i) as.integer(substr(ids,i,i))[group])
cv <- function(fit) {
  X <- model.matrix(fit)
  y <- model.response(model.frame(fit))
  errors <- matrix(NA_real_,length(y),5)
  for(r in 1:5) for(j in 1:5){
    test <- folds[,r]==j
    train <- X[!test,,drop=FALSE]
    beta <- solve(crossprod(train),crossprod(train,y[!test]))
    # Training residuals correct the log-to-price conversion.
    smear <- mean(exp(y[!test]-train%*%beta))
    errors[test,r] <- exp(y[test])-exp(X[test,,drop=FALSE]%*%beta)*smear
  }
  c(n=nobs(fit),adj_R2=summary(fit)$adj.r.squared,RMSE=sqrt(mean(errors^2)),MAE=mean(abs(errors)))
}
models <- as.data.frame(t(vapply(fits,cv,numeric(4))))
print(models)
bench <- read_result("unified_models.csv")[1:5,]
stopifnot(all(models$n==55975),max(abs(as.matrix(models[,2:4])-as.matrix(bench[,c("adj_R2_log","cv_RMSE","cv_MAE")])))<1e-5)
# 4. PBA uncertainty. Account for repeated sales at the same address (CR1).
X <- model.matrix(M5)
inv <- solve(crossprod(X))
scores <- rowsum(X*residuals(M5),group,reorder=FALSE)
V <- crossprod(scores%*%inv)*G/(G-1)*(nrow(X)-1)/(nrow(X)-ncol(X))
b <- coef(M5)
se <- sqrt(diag(V))
z <- b/se
inference <- data.frame(estimate=b,cluster_SE=se,z=z,
                        normal_p=2*pnorm(-abs(z)),cluster_t_p=2*pt(-abs(z),G-1),
                        lower=b-qnorm(.975)*se,upper=b+qnorm(.975)*se)
print(inference[c("roof","mrt","size:roof"),])
# H0: the disclosure log premium is constant across recorded sizes.
ping <- c(20,30,40)
effect <- b["roof"]+b["size:roof"]*log(ping/30)
headline <- data.frame(ping,premium_pct=100*expm1(effect),metres=100*effect/b["mrt"])
print(headline)
# Saved bootstrap draws from bootstrap.R. Recalculate the percentile endpoints.
draws <- read.csv(file.path(folder,"report","figures","door_draws.csv"))
stopifnot(nrow(draws)==999,abs(headline$metres[2]-345.215)<.01)
print(quantile(draws$metres,c(.025,.975)))
if(interactive()) View(headline)
