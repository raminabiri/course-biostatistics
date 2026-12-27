source("r/M20_workshop.R")
k <- length(n)
N <- sum(n)
grand <- mean(d$value)
ssb <- n*(m-grand)^2
ssw <- (n-1)*s2
sst <- sum((d$value-grand)^2)
mse <- sum(ssw)/(N-k)
F0 <- sum(ssb)/(k-1)/mse
w <- n/s2
wm <- weighted.mean(m,w)
h <- sum((1-w/sum(w))^2/(n-1))
welch <- sum(w*(m-wm)^2)/(k-1)/(1+2*(k-2)*h/(k^2-1))
print(data.frame(n,m,s2,ssb,ssw,w,share=w/sum(w),v))
print(c(k=k,N=N,grand=grand,first=d$value[1],within=d$value[1]-m[1],between=m[1]-grand,
        total=d$value[1]-grand,ssb=sum(ssb),ssw=sum(ssw),sst=sst,mse=mse,F=F0,
        eta2=sum(ssb)/sst,wm=wm,h=h,welch=welch,df2=(k^2-1)/(3*h),bf_df=df))
stopifnot(abs(sst-sum(ssw+ssb))<1e-8,abs(welch-oneway.test(value~group,d)$statistic)<1e-8)
tt <- TukeyHSD(fit)$group
width <- qtukey(.95,k,N-k)*sqrt(mse/n[1])
se <- sqrt(mse*(1/n[1]+1/n[3]))
t0 <- (m[3]-m[1])/se
print(c(width=width,SE=se,t=t0,raw_p=2*pt(-abs(t0),N-k),critical=qtukey(.95,k,N-k)))
print(pairwise.t.test(d$value,d$group,p.adjust.method="holm")$p.value)
stopifnot(all(abs(tt[,"diff"]+width-tt[,"upr"])<1e-8))
print(sapply(g,range))
