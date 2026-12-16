# Download official resources locally; run from repository root.
# No external packages. Keep raw data outside Git, especially full address registry.
options(timeout=900)
out <- "final_project/output/raw"
dir.create(out, recursive=TRUE, showWarnings=FALSE)
resources <- data.frame(
 source_id=c("mrt","waste","addresses"),
 rid=c("307a7f61-e302-4108-a817-877ccbfca7c1","a6e90031-7ec4-4089-afb5-361a4efe7202","ce76ca0c-7f94-4935-ab47-1d2a41ca2abb"),
 local_filename=c("mrt_raw.csv","waste_raw.csv","addresses_raw.csv"),
 stringsAsFactors=FALSE)
resources$resource_url <- paste0("https://data.taipei/api/frontstage/tpeod/dataset/resource.download?rid=",resources$rid)
resources$status <- "pending"
resources$bytes <- NA_real_
resources$download_date <- NA_character_
for(i in seq_len(nrow(resources))){
 p <- file.path(out,resources$local_filename[i])
 tmp <- paste0(p,".part")
 tryCatch({
  result <- download.file(resources$resource_url[i],tmp,mode="wb",method="libcurl",quiet=FALSE)
  stopifnot(result==0,file.info(tmp)$size>0)
  header <- readBin(tmp,"raw",n=min(512,file.info(tmp)$size))
  if(any(header==as.raw(0))) stop("Binary or UTF-16 content; inspect manually")
  # Inspect only ASCII delimiters. Big5 and partial UTF-8 sequences are valid here.
  if(length(header)>=3 && identical(header[1:3],as.raw(c(239,187,191)))) header <- header[-(1:3)]
  first <- header[seq_len(match(as.raw(10),header,nomatch=length(header)+1L)-1L)]
  lead <- first[!first %in% as.raw(c(9,13,32))]
  if(!length(lead) || lead[1] %in% charToRaw("<[{")) stop("Unexpected HTML or JSON response")
  if(!any(first==as.raw(44))) stop("CSV header not recognized")
  if(!file.copy(tmp,p,overwrite=TRUE)) stop("Could not write final file")
  resources$status[i] <- "downloaded: inspect schema"
  resources$bytes[i] <- file.info(p)$size
  resources$download_date[i] <- as.character(Sys.Date())
 },error=function(e){resources$status[i] <<- paste("FAILED:",conditionMessage(e))})
 if(file.exists(tmp)) unlink(tmp)
}
write.csv(resources,file.path(out,"download_manifest.csv"),row.names=FALSE)
print(resources[c("source_id","status","bytes")])
# Inventory existing historical ZIP without assuming its internal format.
archive <- "PBA_2021-2026_data.zip"
if(file.exists(archive)){
 inv <- unzip(archive,list=TRUE)
 write.csv(inv,"final_project/output/archive_inventory.csv",row.names=FALSE)
 print(inv)
}
if(any(grepl("^FAILED",resources$status))) stop("One or more official downloads failed; inspect manifest.")
