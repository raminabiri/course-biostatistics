source("r/M13_workshop.R")
stopifnot(all(events %in% 0:1), !anyNA(c(a,b)))
for(x in list(a,b)){
 n <- length(x)
 se <- sd(x)/sqrt(n)
 print(c(n=n,first=x[1],mean=mean(x),ss=sum((x-mean(x))^2),sd=sd(x),se=se))
 for(level in c(.9,.95,.99)){
   crit <- qt((1+level)/2,n-1)
   ci <- mean(x)+c(-1,1)*crit*se
   print(c(level=level,df=n-1,crit=crit,half=crit*se,low=ci[1],high=ci[2]))
   stopifnot(max(abs(ci-t.test(x,conf.level=level)$conf.int))<1e-8)
 }
}
n <- length(events)
z <- qnorm(.975)
for(k in c(sum(events),0)){
 p <- k/n
 den <- 1+z^2/n
 ctr <- (p+z^2/(2*n))/den
 half <- z*sqrt(p*(1-p)/n+z^2/(4*n^2))/den
 ci <- ctr+c(-1,1)*half
 wald <- p+c(-1,1)*z*sqrt(p*(1-p)/n)
 ex <- binom.test(k,n)$conf.int
 print(c(n=n,k=k,p=p,z=z,den=den,center=ctr,half=half,low=ci[1],high=ci[2],
         wald_low=wald[1],wald_high=wald[2],exact_low=ex[1],exact_high=ex[2]))
 stopifnot(max(abs(ci-prop.test(k,n,correct=FALSE)$conf.int))<1e-8)
}
v <- c(var(a)/length(a),var(b)/length(b))
df <- sum(v)^2/sum(v^2/(c(length(a),length(b))-1))
delta <- mean(a)-mean(b)
se <- sqrt(sum(v))
ci <- delta+c(-1,1)*qt(.975,df)*se
print(c(vA=v[1],vB=v[2],delta=delta,se=se,df=df,critical=qt(.975,df),half=qt(.975,df)*se,
        low=ci[1],high=ci[2],reverse_low=-ci[2],reverse_high=-ci[1]))
stopifnot(max(abs(ci-diff_ci))<1e-8)
k <- c(30,20)
N <- c(100,100)
p <- k/N
se <- sqrt(sum(p*(1-p)/N))
print(c(k,N,p,diff=p[1]-p[2],points=100*(p[1]-p[2]),se=se))
print(prop.test(k,N,correct=FALSE)$conf.int)
print(c(larger_n=4*length(a),new_se=sd(a)/sqrt(4*length(a))))
