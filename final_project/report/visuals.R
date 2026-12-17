source("analysis.R",local=TRUE,encoding="UTF-8")
ink <- "#152E42"
green <- "#007567"
rust <- "#B44B25"
grey <- "#465D70"
pale <- "#D5E0E4"
canvas <- function(file,h){
  folder <- if (file %in% c("distance","medians","errors")) "housing/figures" else "figures"
  png(file.path(folder,paste0(file,".png")),width=2000,height=2*h,res=144,bg="white")
  par(mar=rep(0,4),xaxs="i",yaxs="i",family="sans",fg=ink,col=ink)
  plot.new()
  plot.window(c(0,1000),c(h,0))
}
label <- function(x,y,s,col=ink,sz=1.6,b=1,adj=0)
  text(x,y,s,col=col,cex=sz,font=b,adj=c(adj,.5))
dots <- function(y,value,lo,hi,color,shape,axis){
  segments(axis(lo),y,axis(hi),y,col=color,lwd=4)
  for(e in list(lo,hi))segments(axis(e),y-7,axis(e),y+7,col=color,lwd=2)
  points(axis(value),y,pch=shape,cex=2.1,col=color)
}
canvas("distance",430)
axis <- function(z) 132+(z+150)*.733
points(22,23,pch=16,cex=2,col=green)
label(42,23,"M5",green,1.6,2)
points(137,23,pch=18,cex=2.3,col=rust)
label(158,23,"Building-specific slopes",rust,1.6,2)
label(975,23,"Bars show 95% intervals",grey,1.5,1,1)
at <- seq(0,1000,200)
segments(axis(at),56,axis(at),363,col=c(grey,rep(pale,5)),lwd=c(2,rep(1,5)),lty=c(2,rep(1,5)))
label(axis(at),384,at,grey,1.45,1,.5)
label(553,416,"Equivalent metres closer to an MRT entrance",ink,1.55,2,.5)
rows <- c(102,209,316)
label(10,rows,paste(main$ping,"ping"),ink,1.85,2)
for(i in 1:2){
 v <- list(main,flex)[[i]]
 col <- c(green,rust)[i]
 y0 <- rows+c(-17,17)[i]
 dots(y0,v$metres,v$m_lo,v$m_hi,col,c(16,18)[i],axis)
 label(axis(v$m_hi)+15,y0,sprintf("%.0f m",v$metres),col,1.64,2)
}
invisible(dev.off())
canvas("medians",325)
axis <- function(v) 191+(v-45)*38.5
label(7,22,"Recorded ping",grey,1.4,2)
points(250,22,pch=16,col=grey,cex=1.8)
label(270,22,"No rooftop mention",grey,1.55,2)
points(554,22,pch=16,col=green,cex=1.8)
label(574,22,"Rooftop extension disclosed",green,1.55,2)
at <- seq(45,65,5)
segments(axis(at),52,axis(at),253,col=pale)
label(axis(at),273,at,grey,1.45,1,.5)
label(588,307,"Median price per ping (NT$10,000)",ink,1.55,2,.5)
y0 <- seq(68,236,42)
label(10,y0,rownames(raw),ink,1.55,2)
segments(axis(raw[,1]),y0,axis(raw[,2]),y0,lwd=4,col=pale)
for(i in 1:2){
 col <- c(grey,green)[i]
 points(axis(raw[,i]),y0,pch=16,col=col,cex=1.95)
 label(axis(raw[,i])+c(-14,14)[i],y0,sprintf("%.1f",raw[,i]),col,1.4,2,2-i)
}
invisible(dev.off())
canvas("districts",435)
loc <- subset(places,ping==30 & district%in%c("中山區","內湖區","文山區","北投區"))
loc <- loc[order(loc$metres),]
axis <- function(v) 170+v*.405
at <- seq(0,1800,300)
segments(axis(at),54,axis(at),357,col=pale)
label(axis(at),378,at,grey,1.4,1,.5)
label(520,414,"Equivalent metres closer to an MRT entrance",ink,1.6,2,.5)
y0 <- seq(92,320,76)
label(8,22,"30 ping",green,1.65,2)
label(980,22,"District model   /   95% intervals",grey,1.55,1,1)
label(8,y0,c("Zhongshan","Neihu","Wenshan","Beitou"),ink,1.62,2)
dots(y0,loc$metres,loc$m_lo,loc$m_hi,green,16,axis)
label(axis(loc$m_hi)+14,y0,sprintf("%.0f m",loc$metres),green,1.55,2)
invisible(dev.off())
headline <- function(){
  tab <- data.frame(Area=paste(main$ping,"ping"),Premium=sprintf("+%.2f%%",main$premium_pct),
   "MRT distance"=sprintf("%.0f m",main$metres),
   "95% interval"=sprintf("%.0f to %.0f m",main$m_lo,main$m_hi),check.names=FALSE)
  cat(knitr::kable(tab,format="html",align="lrrr",table.attr='class="headline"'))
}
performance <- function(){
  cat(knitr::kable(data.frame(Model=models$model,Added=c("Building type","Size, age, floor, district, quarter","MRT, waste access, management","Top floor and extension flags","Interactions by type and size"),
   "Adj. R²"=sprintf("%.3f",models$adj_R2_log),RMSE=sprintf("%.2f",models$cv_RMSE),MAE=sprintf("%.2f",models$cv_MAE),check.names=FALSE),
   format="html",align="llrrr"))
}
