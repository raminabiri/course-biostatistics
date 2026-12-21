auc <- function(y,p){
 delta <- outer(p[y==1],p[y==0],"-")
 mean((delta>0)+.5*(delta==0))
}
metrics <- function(y,p)c(auc=auc(y,p),brier=mean((y-p)^2),expected=sum(p),observed=sum(y))
d <- read.csv("data/M81_L1.csv")
with(d,{
 print(cbind(d,loss=(p-y)^2,soft=(p+.5)/2))
 print(rbind(original=metrics(y,p),soft=metrics(y,(p+.5)/2),constant=metrics(y,rep(.5,length(p)))))
 for(cut in c(.2,.5,.9)){
   flag <- p>=cut
   print(c(cut=cut,tp=sum(y*flag),fp=sum((1-y)*flag),fn=sum(y*!flag),tn=sum((1-y)*!flag)))
 }
})
d <- read.csv("data/M81_L2.csv")
a <- subset(d,center=="A")
b <- subset(d,center=="B")
fit <- glm(event~age+visits,family=binomial(),data=a)
lp <- predict(fit,b,type="link")
p <- plogis(lp)
y <- b$event
base <- rep(mean(a$event),length(p))
print(coef(fit))
print(head(cbind(b,lp,p),3))
print(rbind(reference=metrics(y,base),model=metrics(y,p)))
print(summary(glm(y~offset(lp),family=binomial()))$coef)
print(summary(glm(y~lp,family=binomial()))$coef)
loss <- (y-p)^2-(y-base)^2
print(c(delta=mean(loss),se=sd(loss)/sqrt(length(y))))
set.seed(8102)
boot <- replicate(2000,{
 i <- sample.int(length(y),replace=TRUE)
 c(delta=mean(loss[i]),auc=auc(y[i],p[i]))
})
print(t(apply(boot,1,quantile,c(.025,.975))))
ref <- read.csv("data/M81_reference_predictions.csv")
stopifnot(max(abs(p-ref$predicted[match(b$id,ref$id)]))<1e-6)
