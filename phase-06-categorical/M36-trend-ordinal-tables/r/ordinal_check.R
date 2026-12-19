d <- read.csv("data/M36_practice.csv")
stopifnot(!anyDuplicated(d$id), all(d$total_response == (d$response==2)))
t <- with(d,table(dose,response))
print(t)
n <- sum(t)
a <- t[,3]
b <- rowSums(t)
s <- as.numeric(rownames(t))
p <- sum(a)/n
w <- s-weighted.mean(s,b)
num <- sum(a*w)
den <- sqrt(p*(1-p)*sum(b*w^2))
print(c(n=n,events=sum(a),p=p,weighted=sum(b*w^2),num=num,den=den,z=num/den))
fit <- prop.trend.test(a,b,score=s)
stopifnot(isTRUE(all.equal(unname(fit$statistic),(num/den)^2)))
print(fit)
for (scores in list(c(0,1,2), c(0,1,5))) {
  x <- scores[d$dose+1]
  y <- d$response
  r <- cor(x,y)
  stat <- (n-1)*r^2
  print(c(scores, r=r, statistic=stat, p=pchisq(stat,1,lower.tail=FALSE)))
  pairs <- combn(n,2)
  signprod <- sign(x[pairs[1,]]-x[pairs[2,]])*sign(y[pairs[1,]]-y[pairs[2,]])
  agree <- sum(signprod>0)
  disagree <- sum(signprod<0)
  print(c(total=ncol(pairs),agree=agree,disagree=disagree,ties=sum(signprod==0),
          usable=agree+disagree,gamma=(agree-disagree)/(agree+disagree)))
}
