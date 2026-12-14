# Run only after completing the input CSVs. Coordinates must be WGS84.
if(!requireNamespace("sf",quietly=TRUE)) stop("Install sf first: install.packages('sf')")
read <- function(path) read.csv(path,fileEncoding="UTF-8",stringsAsFactors=FALSE,colClasses="character")
base <- "final_project/"
d <- read(paste0(base,"output/pilot_transactions.csv"))
g <- read(paste0(base,"inputs/address_matches.csv"))
w <- read(paste0(base,"inputs/waste_stops.csv"))
m <- read(paste0(base,"inputs/mrt_entrances.csv"))
stopifnot(nrow(g)>0,nrow(w)>0,nrow(m)>0)
stopifnot(!anyDuplicated(g$address_key),!anyDuplicated(w$stop_id),!anyDuplicated(m$entrance_id))
g <- subset(g,match_quality=="verified" & !is.na(building_id) & nzchar(building_id))
stopifnot(nrow(g)>0)
points <- function(x) {
 x$longitude <- as.numeric(x$longitude); x$latitude <- as.numeric(x$latitude)
 stopifnot(all(is.finite(x$longitude)&is.finite(x$latitude)),all(x$longitude>120 & x$longitude<122),all(x$latitude>24 & x$latitude<26))
 sf::st_transform(sf::st_as_sf(x,coords=c("longitude","latitude"),crs=4326),3826)
}
a <- points(g); b <- points(w); c <- points(m)
dw <- sf::st_distance(a,b); dm <- sf::st_distance(a,c)
dw <- matrix(as.numeric(dw),nrow=nrow(a)); dm <- matrix(as.numeric(dm),nrow=nrow(a))
g$waste_distance_m <- apply(dw,1,min)
g$waste_stops_300m <- rowSums(dw<=300)
g$mrt_distance_m <- apply(dm,1,min)
# Do not infer schedule availability from missing times. Evening schedule work follows validation.
j <- match(d$address_key,g$address_key)
for(n in c("building_id","match_quality","waste_distance_m","waste_stops_300m","mrt_distance_m")) d[[n]] <- g[[n]][j]
d$matched <- !is.na(j)
print(table(d$DISTRICT,d$matched))
print(table(d$building_group,d$matched))
write.csv(d,paste0(base,"output/pilot_spatial_features.csv"),row.names=FALSE,fileEncoding="UTF-8")
cat("Matched:",sum(d$matched),"/",nrow(d),"\n")
