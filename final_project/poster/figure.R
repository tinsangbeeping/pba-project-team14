# Run from the poster folder after report/inspect.R to refresh the PowerPoint image.
v <- read.csv("../report/figures/estimates_R.csv",encoding="UTF-8")
v <- subset(v,district=="Taipei")
ink <- "#142F43"
png("distance.png",width=2100,height=1110,res=192,pointsize=12,bg="white")
par(mar=c(3.9,5.6,2.7,1),fg=ink,col.axis=ink,xaxs="i",yaxs="i")
plot.new()
plot.window(c(-130,1110),c(.55,3.45))
abline(v=seq(0,1000,250),col=c("#637986",rep("#DFE7EB",4)),lty=c(2,rep(1,4)),lwd=3)
axis(1,at=seq(0,1000,250),tick=FALSE,cex.axis=1.2,mgp=c(2,.4,0))
axis(2,at=3:1,labels=paste(c(20,30,40),"ping"),tick=FALSE,las=1,cex.axis=1.18,font=2)
mtext("Equivalent metres closer to an MRT entrance",1,line=2,font=2,cex=1.2)
for(i in 1:2){
 z <- v[v$model==c("M5","type_slopes")[i],]
 y <- 3:1+c(.17,-.17)[i]
 col <- c("#007567","#AA421D")[i]
 arrows(z$m_lo,y,z$m_hi,y,code=3,angle=90,length=.07,lwd=4,col=col)
 points(z$metres,y,col=col,pch=c(16,18)[i],cex=2)
 text(z$m_hi+18,y,paste(round(z$metres),"m"),adj=0,col=col,font=2,cex=1.12)
}
mtext("M5",3,line=1,adj=0,col="#007567",font=2,cex=1.12)
mtext("Alternative",3,line=1,adj=.27,col="#AA421D",font=2,cex=1.12)
mtext("Bars show 95% intervals",3,line=1,adj=1,col=ink,cex=1.08)
invisible(dev.off())
