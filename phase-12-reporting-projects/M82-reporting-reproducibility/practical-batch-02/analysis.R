# Run inside practical-batch-02. Base R implementation; not executed here.
d <- read.csv("diagnostic.csv")
w <- function(x,n,z=qnorm(.975)){
 p<-x/n; a<-1+z^2/n; m<-(p+z^2/(2*n))/a
 h<-z*sqrt(p*(1-p)/n+z^2/(4*n^2))/a
 c(p=p,lo=m-h,hi=m+h)
}
print(rbind(Se=w(24,30),Sp=w(40,50),PPV=w(24,34),NPV=w(40,46)))
m <- read.csv("review.csv")
y<-log((m$event_t/m$n_t)/(m$event_c/m$n_c))
v<-1/m$event_t-1/m$n_t+1/m$event_c-1/m$n_c
wt<-1/v; mu<-sum(wt*y)/sum(wt)
Q<-sum(wt*(y-mu)^2); df<-nrow(m)-1
tau<-max(0,(Q-df)/(sum(wt)-sum(wt^2)/sum(wt)))
print(c(RR=exp(mu),exp(mu+c(-1,1)*qnorm(.975)/sqrt(sum(wt))),Q=Q,tau2=tau))
p<-read.csv("predictions.csv"); a<-p$observed
r<-rank(p$predicted); n1<-sum(a); n0<-length(a)-n1
print(c(AUC=(sum(r[a==1])-n1*(n1+1)/2)/(n1*n0),
 Brier=mean((p$predicted-a)^2),OE=sum(a)/sum(p$predicted)))
print(table(a,p$predicted>=.5))
