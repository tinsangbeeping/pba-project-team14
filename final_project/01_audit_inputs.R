# Run from repo root. No extra packages required.
out <- "final_project/output"
dir.create(out, recursive=TRUE, showWarnings=FALSE)
archive <- "PBA_2021-2026_data.zip"
if(file.exists(archive)) {
 z <- unzip(archive,list=TRUE)
 write.csv(z,file.path(out,"archive_inventory.csv"),row.names=FALSE)
 print(z)
}
d <- read.csv("data/processed/taipei_residential_sales.csv",fileEncoding="UTF-8",stringsAsFactors=FALSE)
required <- c("DISTRICT","LOCATION","SDATE","year","building_group","FAREA","price_per_ping_10k_ntd","RULE","UPNOTE","PBUILD","FDATE")
stopifnot(all(required %in% names(d)))
d <- subset(d,year==2026 & building_group %in% c("Walk-up apartment","High-rise (11+ floors)") & is.finite(FAREA) & FAREA>0 & is.finite(price_per_ping_10k_ntd) & price_per_ping_10k_ntd>0 & !is.na(DISTRICT) & nzchar(DISTRICT))
stopifnot(nrow(d)==247)
# Address key is the original district + address, NOT a verified building ID.
d$address_key <- paste(enc2utf8(d$DISTRICT),enc2utf8(d$LOCATION),sep="|")
d$pilot_id <- seq_len(nrow(d))
write.csv(d,file.path(out,"pilot_transactions.csv"),row.names=FALSE,fileEncoding="UTF-8")
keys <- unique(d[c("address_key","DISTRICT","LOCATION")])
write.csv(keys,file.path(out,"address_candidates.csv"),row.names=FALSE,fileEncoding="UTF-8")
print(table(d$DISTRICT,d$building_group))
print(table(d$building_group,d$RULE,useNA="ifany"))
print(table(d$building_group,d$UPNOTE,useNA="ifany"))
print(colSums(is.na(d[required]) | d[required]==""))
cat("Pilot rows:",nrow(d),"Unique address strings:",nrow(keys),"\n")
