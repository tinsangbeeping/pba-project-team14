# Diagnostic only; run from repository root.
base <- "final_project/"
out <- paste0(base,"output/")
dir.create(out,recursive=TRUE,showWarnings=FALSE)
paths <- c("source_manifest","address_matches","waste_stops","waste_schedule","mrt_entrances","building_services","unit_features")
read <- function(p) read.csv(p,fileEncoding="UTF-8",stringsAsFactors=FALSE,colClasses="character")
missing <- function(x) is.na(x) | trimws(x)==""
audit <- do.call(rbind,lapply(paths,function(name) {
 p <- paste0(base,"inputs/",name,".csv")
 if(!file.exists(p)) return(data.frame(input=name,rows=NA_integer_,status="file missing"))
 x <- read(p)
 data.frame(input=name,rows=nrow(x),status=if(nrow(x)==0)"header only" else "records present: verify quality")
}))
print(audit)
write.csv(audit,paste0(out,"input_readiness.csv"),row.names=FALSE)
p <- paste0(out,"pilot_spatial_features.csv")
if(file.exists(p)){
 d <- read(p)
 matched <- d$matched=="TRUE"
 matched[is.na(matched)] <- FALSE
 coverage <- aggregate(cbind(total=rep(1,nrow(d)),matched=as.integer(matched)),list(district=d$DISTRICT,type=d$building_group),sum)
 coverage$match_rate <- coverage$matched/coverage$total
 print(coverage)
 write.csv(coverage,paste0(out,"match_coverage.csv"),row.names=FALSE,fileEncoding="UTF-8")
 stopifnot(!anyDuplicated(d$pilot_id))
} else cat("Spatial pilot not yet produced.\n")
if(any(is.na(audit$rows)|audit$rows==0)) cat("Some inputs not yet populated; no claim of complete dataset.\n")
