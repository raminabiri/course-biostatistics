d <- read.csv("data/M45_pvalues.csv")
stopifnot(!anyDuplicated(d$test), all(d$p_raw >= 0 & d$p_raw <= 1))
d <- d[order(d$p_raw),]
p <- d$p_raw
m <- length(p)
i <- seq_along(p)
alpha <- .05
h <- sum(1/i)
cat("m, alpha, family risk, Bonferroni, Sidak, harmonic\n")
print(c(m, alpha, 1-(1-alpha)^m, alpha/m, 1-(1-alpha)^(1/m), h),digits=10)
left <- m+1-i
bonf <- pmin(1,m*p)
sidak <- 1-(1-p)^m
holm <- pmin(1,cummax(left*p))
hoch <- pmin(1,rev(cummin(rev(left*p))))
bh <- pmin(1,rev(cummin(rev(m*p/i))))
by <- pmin(1,rev(cummin(rev(h*m*p/i))))
results <- cbind(bonferroni=bonf,holm=holm,hochberg=hoch,BH=bh,BY=by)
for(method in colnames(results)){
  stopifnot(max(abs(results[,method]-p.adjust(p,method)))<1e-12)
}
stopifnot(max(abs(sidak+expm1(m*log1p(-p))))<1e-12)
print(data.frame(test=d$test,p,remaining=left,limit=alpha/left,
                 product=left*p,holm,hoch,BH_limit=i*alpha/m,BH_raw=m*p/i,bh,by),
      row.names=FALSE,digits=7)
for (name in colnames(results)){
  cat(name,d$test[results[,name]<=alpha],"\n")
}
