# Run in final_project/report. Base R, UTF-8, no network required.
read_out <- function(name) read.csv(file.path("../output",name), encoding="UTF-8", check.names=FALSE)
sales <- read.csv(gzfile("../output/garbage_sales.csv.gz"),encoding="UTF-8")
d <- subset(sales, common_sample)
stopifnot(nrow(d)==55975, length(unique(d$door_group))==27455)
w <- subset(d, building_type=="Walk-up apartment" & top_floor==1)
stopifnot(nrow(w)==4555,sum(w$rooftop_note)==2344)
band <- cut(w$floor_area_ping,c(0,20,25,30,35,Inf),right=FALSE,
            labels=c("<20","20 to <25","25 to <30","30 to <35","35+"))
raw <- tapply(w$price_per_ping_10k_ntd,list(band,w$rooftop_note),median)
models <- read_out("unified_models.csv")[1:5,]
folds <- read_out("unified_folds.csv")
for(i in 1:5) {
  f <- folds[folds$model==models$model[i],]
  stopifnot(nrow(f)==25,all(tapply(f$sales,f[["repeat"]],sum)==nrow(d)),
    abs(sqrt(weighted.mean(f$RMSE^2,f$sales))-models$cv_RMSE[i])<1e-6)
}
mid <- as.numeric(d$building_type=="Mid-rise with elevator")
high <- as.numeric(d$building_type=="High-rise (11+ floors)")
walk <- 1-mid-high
size <- log(d$floor_area_ping/30)
D <- model.matrix(~factor(district)+factor(sale_quarter),data=d)
x <- cbind(D,mid,high,area=size,age=d$age_years,relative=d$relative_floor,
           mrt=-d$mrt_distance_m/100,evening=-d$evening_distance_m/100,
           fixed=-d$dropoff_m/100,org=as.numeric(d$management_org=="有"),
           top=d$top_floor,roof=as.numeric(d$rooftop_note),other=as.numeric(d$other_extension_note),
           balcony=as.numeric(d$balcony_extension_note))
for(v in c("evening","top","roof")) x <- cbind(x,x[,v]*mid,x[,v]*high)
x <- cbind(x,roof_size=x[,"roof"]*size)
alt <- x
for(g in list(mid,high)) alt <- cbind(alt,g*size,g*x[,"age"],g*x[,"mrt"],g*x[,"roof_size"])
for(g in list(walk,mid,high)) alt <- cbind(alt,g*size^2,g*size*x[,"top"])
regional <- x
for(area in sort(unique(d$district))[-1]){
  z <- as.numeric(d$district==area)
  block <- cbind(z*x[,"mrt"],z*x[,"age"],z*walk*x[,"roof"],z*walk*x[,"top"])
  colnames(block) <- paste(c("mrt","age","roof","top"),area)
  regional <- cbind(regional,block)
}
estimate <- function(X,model,areas="Taipei"){
  n <- nrow(X)
  k <- ncol(X)
  y <- log(d$price_per_ping_10k_ntd)
  bread <- solve(crossprod(X))
  b <- drop(bread %*% crossprod(X,y))
  e <- drop(y-X%*%b)
  if(model=="M5") stopifnot(abs(1-sum(e^2)/(n-k)/var(y)-models$adj_R2_log[5])<1e-7)
  score <- rowsum(X*e,d$door_group,reorder=FALSE)
  G <- nrow(score)
  V <- crossprod(score%*%bread)*G/(G-1)*(n-1)/(n-k)
  q <- qt(.975,G-1)
  # Fieller interval with the full covariance of both slopes.
  ratio <- function(u,v){
    a <- sum(u*b)
    h <- sum(v*b)
    A <- h^2-q^2*sum(v*(V%*%v))
    if(A<=0 || h<=0) return(rep(NA_real_,3))
    B <- a*h-q^2*sum(u*(V%*%v))
    C <- a^2-q^2*sum(u*(V%*%u))
    c(a/h,(B+c(-1,1)*sqrt(max(0,B^2-A*C)))/A)
  }
  do.call(rbind,lapply(areas,function(place){
    v <- function(nm) as.numeric(colnames(X)%in%c(nm,paste(nm,place)))
    do.call(rbind,lapply(c(20,30,40),function(p){
      u <- v("roof")+v("roof_size")*log(p/30)
      m <- ratio(u,v("mrt")/100)
      a <- ratio(u,-v("age"))
      data.frame(model=model,district=place,ping=p,premium_pct=100*expm1(sum(u*b)),
                 metres=m[1],m_lo=m[2],m_hi=m[3],years=a[1],yr_lo=a[2],yr_hi=a[3])
    }))
  }))
}
main <- estimate(x,"M5")
flex <- estimate(alt,"type_slopes")
places <- estimate(regional,"district",sort(unique(d$district)))
results <- rbind(main,flex,places)
reference <- read_out("equivalents.csv")
key <- function(z) paste(z$model,z$district,z$ping)
reference <- reference[match(key(results),key(reference)),]
for(nm in names(results)[4:10]){
  stopifnot(identical(is.na(results[[nm]]),is.na(reference[[nm]])),
            max(abs(results[[nm]]-reference[[nm]]),na.rm=TRUE)<.001)
}
dir.create("figures",showWarnings=FALSE)
write.csv(results,"figures/estimates_R.csv",row.names=FALSE,fileEncoding="UTF-8")
write.csv(data.frame(ping=rownames(raw),unflagged=raw[,1],flagged=raw[,2]),"figures/medians_R.csv",row.names=FALSE)
invisible(main)
