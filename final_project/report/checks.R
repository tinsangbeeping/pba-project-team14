# Run via report.qmd or inspect.R after analysis.R and visuals.R.
y <- log(d$price_per_ping_10k_ntd)
bread <- solve(crossprod(x))
b <- drop(bread %*% crossprod(x,y))
res <- y-drop(x%*%b)
score <- rowsum(x*res,d$door_group,reorder=FALSE)
G <- nrow(score)
V <- crossprod(score%*%bread)*G/(G-1)*(nrow(x)-1)/(nrow(x)-ncol(x))
vif <- diag(solve(cor(x[,-1])))
h <- rowSums((x%*%bread)*x)
terms <- c("roof","mrt","roof_size","age","evening","top")
se <- sqrt(diag(V))[terms]
beta <- b[terms]
p <- 2*pt(-abs(beta/se),G-1)
coef_table <- data.frame(Term=c("Rooftop at 30 ping","MRT, 100 m closer","Rooftop × log size","Age, one year older","Evening stop, 100 m closer","Top floor"),
   Estimate=beta,SE=se,p=p,VIF=vif[terms],row.names=NULL)
write.csv(coef_table,"figures/coefficients_R.csv",row.names=FALSE)
# Exclude highest-leverage 1% and refit to check dependence on extreme designs.
keep <- h<=quantile(h,.99)
bt <- lm.fit(x[keep,],y[keep])$coefficients
trimmed <- unname(100*bt["roof"]/bt["mrt"])
checks <- data.frame(max_leverage=max(h), excluded=sum(!keep),metres=trimmed)
write.csv(checks,"figures/influence_R.csv",row.names=FALSE)
coefficients_table <- function(){
  tab <- coef_table
  tab$Estimate <- sprintf("%.4f",tab$Estimate)
  tab$SE <- sprintf("%.4f",tab$SE)
  tab$p <- ifelse(tab$p<.001,"<0.001",sprintf("%.3f",tab$p))
  tab$VIF <- sprintf("%.2f",tab$VIF)
  cat(knitr::kable(tab,format="html",align="lrrrr"))
}
errors <- subset(read_out("unified_residuals.csv"),model=="M5" & grouping=="predicted_decile")
canvas("errors",310)
x0 <- seq(96,949,length.out=10)
for(tick in seq(0,30,10)){
 yy <- 238-6.2*tick
 segments(56,yy,990,yy,col=pale)
 label(40,yy,tick,grey,1.4,1,1)
}
rect(x0-29,238,x0+29,238-6.2*errors$RMSE,col=c(rep(green,9),rust),border=NA)
label(x0,238-6.2*errors$RMSE-16,sprintf("%.1f",errors$RMSE),ink,1.48,2,.5)
label(x0,257,1:10,grey,1.42,1,.5)
label(520,291,"Predicted price group, lowest to highest",ink,1.55,2,.5)
invisible(dev.off())
draws <- read.csv("figures/door_draws.csv")
stopifnot(nrow(draws)==999,all(draws$mrt_log>0),
          max(abs(draws$metres-100*draws$roof_log/draws$mrt_log))<1e-6)
boot_ci <- quantile(draws$metres,c(.025,.975))
canvas("bootstrap",335)
histogram <- hist(draws$metres,breaks=seq(10*floor(min(draws$metres)/10),10*ceiling(max(draws$metres)/10),10),plot=FALSE)
ax <- function(x) 65+(x-180)*2.69
rect(ax(histogram$mids-4.6),251,ax(histogram$mids+4.6),251-histogram$counts/max(histogram$counts)*174,
     border=NA,col=ifelse(histogram$mids<boot_ci[1]|histogram$mids>boot_ci[2],pale,green))
cuts <- c(boot_ci[1],main$metres[2],boot_ci[2])
segments(ax(cuts),60,ax(cuts),254,lty=c(2,1,2),lwd=2,col=c(grey,rust,grey))
label(ax(cuts),34,sprintf("%.0f m",cuts),c(grey,rust,grey),1.65,2,.5)
label(ax(seq(200,500,50)),274,seq(200,500,50),grey,1.5,1,.5)
label(500,313,"30-ping equivalent distance in metres",ink,1.7,2,.5)
invisible(dev.off())
