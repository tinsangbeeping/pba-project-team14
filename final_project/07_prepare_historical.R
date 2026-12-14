# Extract nested MOI historical archives; retain original records locally.
# Run from repo root; base R only.
options(stringsAsFactors=FALSE)
out <- "final_project/output"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
outer <- "PBA_2021-2026_data.zip"
tmp <- tempfile("historical-")
dir.create(tmp)
inv <- unzip(outer,list=TRUE)
stopifnot(all(grepl("^PBA_data_[0-9]{4}Q[1-4]\\.zip$",inv$Name)))
unzip(outer,exdir=tmp)
read_one <- function(name){
 path <- file.path(tmp,name)
 members <- unzip(path,list=TRUE)
 f <- members$Name[tolower(basename(members$Name))=="a_lvr_land_a.csv"]
 stopifnot(length(f)==1)
 sub <- tempfile("quarter-",tmpdir=tmp)
 dir.create(sub)
 unzip(path,files=f,exdir=sub)
 d <- read.csv(file.path(sub,f),fileEncoding="UTF-8-BOM",check.names=FALSE,colClasses="character",na.strings=c("","NA"))
 stopifnot(ncol(d)>=31,grepl("transaction",d[1,2],ignore.case=TRUE))
 d <- d[-1,,drop=FALSE]
 # Fixed positions verified against bilingual MOI header. Check Chinese names to avoid silent schema drift.
 expected <- c("鄉鎮市區","交易標的","土地位置建物門牌","土地移轉總面積平方公尺")
 stopifnot(identical(enc2utf8(names(d)[1:4]),expected),enc2utf8(names(d)[23])=="單價元平方公尺",enc2utf8(names(d)[28])=="編號")
 data.frame(district=d[[1]],target=d[[2]],address=d[[3]],roc_date=d[[8]],floor_raw=d[[10]],total_floors_raw=d[[11]],building_type_raw=d[[12]],main_use=d[[13]],material=d[[14]],completion_roc=d[[15]],area_m2=d[[16]],rooms=d[[17]],halls=d[[18]],bathrooms=d[[19]],partition=d[[20]],management_org=d[[21]],total_price_ntd=d[[22]],unit_price_ntd_m2=d[[23]],parking_type=d[[24]],parking_area_m2=d[[25]],parking_price_ntd=d[[26]],notes=d[[27]],source_id=d[[28]],main_area_m2=d[[29]],aux_area_m2=d[[30]],balcony_area_m2=d[[31]],elevator=if(ncol(d)>=32)d[[32]] else NA_character_,archive=name,internal_marker=paste(members$Name[grepl("^[0-9]{3}S[1-4]$",members$Name)],collapse=";"))
}
d <- do.call(rbind,lapply(inv$Name,read_one))
num <- function(x)suppressWarnings(as.numeric(x))
for(k in c("area_m2","rooms","halls","bathrooms","total_price_ntd","unit_price_ntd_m2","parking_area_m2","parking_price_ntd","main_area_m2","aux_area_m2","balcony_area_m2")) d[[k]] <- num(d[[k]])
roc_date <- function(x){
 x <- trimws(x)
 good <- !is.na(x)&grepl("^[0-9]{7}$",x)
 out <- as.Date(rep(NA_character_,length(x)))
 out[good] <- as.Date(paste0(as.integer(substr(x[good],1,3))+1911,"-",substr(x[good],4,5),"-",substr(x[good],6,7)),format="%Y-%m-%d")
 out
}
d$sale_date <- roc_date(d$roc_date)
d$completion_date <- roc_date(d$completion_roc)
d$year <- as.integer(format(d$sale_date,"%Y"))
d$age_years <- as.numeric(d$sale_date-d$completion_date)/365.25
d$age_years[which(d$age_years<0)] <- NA_real_
d$price_per_ping_10k_ntd <- d$unit_price_ntd_m2*3.305785/10000
d$floor_area_ping <- d$area_m2/3.305785
d$building_type <- ifelse(grepl("^公寓",d$building_type_raw),"Walk-up apartment",ifelse(grepl("^華廈",d$building_type_raw),"Mid-rise with elevator",ifelse(grepl("^住宅大樓",d$building_type_raw),"High-rise (11+ floors)",NA_character_)))
d$explicit_residential <- !is.na(d$main_use)&d$main_use=="住家用"
d$special_note <- !is.na(d$notes)&nzchar(d$notes)
# Preserve conflicting duplicate IDs for manual review rather than selecting one.
id <- d$source_id
dupe <- !is.na(id)&nzchar(id)&(duplicated(id)|duplicated(id,fromLast=TRUE))
write.csv(d[dupe,],file.path(out,"historical_duplicate_review.csv"),row.names=FALSE,fileEncoding="UTF-8")
# Retain source records, exclude repeated ID groups from preliminary analysis.
keep <- !dupe & !is.na(id)&nzchar(id)&!is.na(d$year)&d$year>=2021&d$year<=2026 & d$target %in% c("房地(土地+建物)","房地(土地+建物)+車位") & !is.na(d$building_type)&is.finite(d$price_per_ping_10k_ntd)&d$price_per_ping_10k_ntd>0&is.finite(d$floor_area_ping)&d$floor_area_ping>0
z <- d[which(keep),]
write.csv(d,file.path(out,"historical_raw_normalized.csv"),row.names=FALSE,fileEncoding="UTF-8")
write.csv(z,file.path(out,"historical_transactions.csv"),row.names=FALSE,fileEncoding="UTF-8")
write.csv(as.data.frame(table(d$archive,d$internal_marker)),file.path(out,"historical_archive_markers.csv"),row.names=FALSE,fileEncoding="UTF-8")
write.csv(as.data.frame(table(z$year,z$district,z$building_type)),file.path(out,"historical_coverage.csv"),row.names=FALSE,fileEncoding="UTF-8")
cat("Raw:",nrow(d),"preliminary eligible:",nrow(z),"duplicate ID rows:",sum(dupe),"\n")
print(table(z$year))
unlink(tmp,recursive=TRUE)
