d <- read.csv("data/M38_practice.csv")
tab <- with(d,table(group,factor(success,levels=c(1,0)),stratum))
print(tab)
crude <- apply(tab,1:2,sum)
print(crude)
print(crude[1,1]*crude[2,2]/(crude[1,2]*crude[2,1]))
fit <- mantelhaen.test(tab,correct=FALSE)
print(fit)
theta <- as.numeric(fit$estimate)
one <- function(x) {
  n <- sum(x)
  a <- x[1,1]
  r <- sum(x[1,])
  m <- sum(x[,1])
  expected <- r*m/n
  variance <- r*(n-r)*m*(n-m)/(n*n*(n-1))
  odds <- x[1,1]*x[2,2]/(x[1,2]*x[2,1])
  root <- uniroot(function(z) z*(n-r-m+z)-theta*(r-z)*(m-z),
                  c(max(0,r+m-n),min(r,m)),tol=1e-12)$root
  counts <- c(root,r-root,m-root,n-r-m+root)
  c(odds=odds,expected=expected,variance=variance,residual=a-expected,
    ad=x[1,1]*x[2,2]/n,bc=x[1,2]*x[2,1]/n,
    fitted=root,component=(a-root)^2*sum(1/counts))
}
parts <- apply(tab,3,one)
print(parts)
stat <- sum(parts["residual",])^2/sum(parts["variance",])
stopifnot(abs(stat-fit$statistic)<1e-10)
bd <- sum(parts["component",])
print(c(bd=bd,p=pchisq(bd,1,lower.tail=FALSE)))
rates <- with(d,tapply(success,list(group,stratum),mean))
print(rates)
print(rowMeans(rates))
print(rates[1,]-rates[2,])
print(with(d,tapply(success,group,mean)))
