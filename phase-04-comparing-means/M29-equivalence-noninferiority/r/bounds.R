d <- read.csv("data/means.csv")
new <- d$value[d$group_id==1]
reference <- d$value[d$group_id==0]
lower <- t.test(new,reference,mu=-2,alternative="greater",var.equal=TRUE)
upper <- t.test(new,reference,mu=2,alternative="less",var.equal=TRUE)
both <- t.test(new,reference,conf.level=.90,var.equal=TRUE)
print(c(n1=length(new),n0=length(reference),m1=mean(new),m0=mean(reference),
        v1=var(new),v0=var(reference),se=both$stderr,df=both$parameter))
print(c(critical=qt(.95,both$parameter),half=qt(.95,both$parameter)*both$stderr))
print(c(lower$statistic,lower$p.value,upper$statistic,upper$p.value))
print(both$conf.int)
print(both$p.value)
stopifnot(isTRUE(all.equal(c(lower$conf.int[1],upper$conf.int[2]),as.numeric(both$conf.int))))
e <- read.csv("data/proportions.csv")
v <- e[[3]]
p <- tapply(v,e$group_id,mean)
n <- table(e$group_id)
print(table(e$group_id,v))
d <- unname(p["1"]-p["0"])
se <- sqrt(sum(p*(1-p)/n))
z <- (d-c(-.12,.12))/se
print(c(d=d,se=se,z=z,pL=pnorm(-z[1]),pU=pnorm(z[2])))
print(d+qnorm(c(.05,.95))*se)
print(d+qnorm(c(.025,.975))*se)
