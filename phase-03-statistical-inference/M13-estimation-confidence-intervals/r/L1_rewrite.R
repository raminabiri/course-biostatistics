d <- read.csv("data/L1_rewrite.csv")
for (i in seq_along(c("ct","log10_cfu","fold_change"))) {
 name <- c("ct","log10_cfu","fold_change")[i]
 mu <- c(20,6,1)[i]
 x <- na.omit(d[[name]])
 n <- length(x); m <- mean(x); s <- sd(x); se <- s/sqrt(n)
 test <- t.test(x,mu=mu,conf.level=.95)
 ci <- m+c(-1,1)*qt(.975,n-1)*se
 stopifnot(isTRUE(all.equal(as.numeric(test$conf.int),ci,tolerance=1e-10)))
 print(c(n=n,mean=m,sd=s,se=se,lo=ci[1],hi=ci[2],t=unname(test$statistic),p=test$p.value,d=(m-mu)/s,diff_lo=ci[1]-mu,diff_hi=ci[2]-mu))
 if(i==2) print(10^c(m,ci))
}
