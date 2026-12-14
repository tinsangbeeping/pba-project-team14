# Prepare usable features from existing snapshot. Run from repository root.
out <- "final_project/output"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
s <- read.csv("data/processed/taipei_residential_sales.csv",fileEncoding="UTF-8",stringsAsFactors=FALSE)
s <- subset(s,year==2026 & building_group %in% c("Walk-up apartment","Mid-rise with elevator","High-rise (11+ floors)") & is.finite(FAREA) & FAREA>0 & is.finite(price_per_ping_10k_ntd) & price_per_ping_10k_ntd>0 & !is.na(DISTRICT) & nzchar(DISTRICT))
stopifnot(nrow(s)==338)
s$transaction_id <- sprintf("snapshot-%04d",seq_len(nrow(s)))
s$district <- factor(enc2utf8(s$DISTRICT))
s$building_type <- factor(s$building_group,levels=c("Walk-up apartment","Mid-rise with elevator","High-rise (11+ floors)"))
s$log_price <- log(s$price_per_ping_10k_ntd)
s$log_area <- log(s$FAREA)
s$rooms <- suppressWarnings(as.numeric(s$BUILD_R))
s$bathrooms <- suppressWarnings(as.numeric(s$BUILD_B))
s$parking_included <- ifelse(s$UPNOTE=="是",1L,ifelse(s$UPNOTE=="否",0L,NA_integer_))
s$residential_use <- ifelse(is.na(s$PBUILD)|!nzchar(s$PBUILD),NA_integer_,as.integer(s$PBUILD=="住家用"))
# Match only one explicitly recorded above-ground floor, optionally balcony etc.
# Multi-floor, basement, roof, mezzanine or parking-level sales are not assigned a single floor.
cn <- c("一","二","三","四","五","六","七","八","九")
nums <- c(setNames(1:9,cn),setNames(10,"十"),setNames(11:19,paste0("十",cn)),setNames(20,"二十"),setNames(21:29,paste0("二十",cn)),setNames(30,"三十"),setNames(31:39,paste0("三十",cn)),setNames(40,"四十"))
parse_floor <- function(z) {
 if(is.na(z)||!nzchar(z)) return(NA_integer_)
 parts <- trimws(strsplit(enc2utf8(z),"[,，、]")[[1]])
 allowed <- c("陽臺","陽台","電梯樓梯間","平台","騎樓")
 f <- parts[grepl("^[一二三四五六七八九十]+層$",parts)]
 if(length(f)!=1L || any(!parts %in% c(f,allowed))) return(NA_integer_)
 as.integer(nums[sub("層$","",f)])
}
s$floor_number <- vapply(s$SBUILD,parse_floor,integer(1))
s$ground_floor <- ifelse(is.na(s$floor_number),NA_integer_,as.integer(s$floor_number==1L))
s$fourth_floor <- ifelse(is.na(s$floor_number),NA_integer_,as.integer(s$floor_number==4L))
s$log_floor <- log(s$floor_number)
s$month <- suppressWarnings(as.integer(substr(as.character(s$SDATE),4,5)))
s$month[!s$month %in% 1:12] <- NA_integer_
s$address_key <- paste(enc2utf8(s$DISTRICT),enc2utf8(s$LOCATION),sep="|")
# Candidate grouping only: strip suffix after a single unambiguous door number.
# Never use candidate addresses as verified geocodes.
candidate <- function(z) {
 z <- enc2utf8(z)
 if(is.na(z)||!grepl("^[^號,，、]+號(?:之[0-9]+)?(?:[一二三四五六七八九十百0-9]+樓(?:之[0-9]+)?|)$",z,perl=TRUE)) return(NA_character_)
 sub("[一二三四五六七八九十百0-9]+樓(?:之[0-9]+)?$","",z,perl=TRUE)
}
s$building_candidate <- vapply(s$LOCATION,candidate,character(1))
s$group_candidate <- ifelse(is.na(s$building_candidate),s$address_key,paste(enc2utf8(s$DISTRICT),s$building_candidate,sep="|"))
write.csv(s,file.path(out,"structural_transactions.csv"),row.names=FALSE,fileEncoding="UTF-8")
fields <- c("log_price","log_area","building_type","district","floor_number","rooms","bathrooms","parking_included","residential_use","month","building_candidate")
audit <- data.frame(variable=fields,available=vapply(s[fields],function(x)sum(!is.na(x)),integer(1)),total=nrow(s))
write.csv(audit,file.path(out,"structural_availability.csv"),row.names=FALSE)
print(audit)
print(table(s$building_type,s$residential_use,useNA="ifany"))
