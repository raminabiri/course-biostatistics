d <- read.csv("data/measurements.csv"); a <- d$value[d$group=="A"]
run <- function(x,mu) sapply(c("greater","less","two.sided"),function(s) t.test(x,mu=mu,alternative=s)$p.value)
t.test(a,mu=50,alternative="greater"); run(a,50)

run(a+50,100); run(100-a,50)

p <- read.csv("data/L01_paired_ct.csv")
stopifnot(!anyDuplicated(p$id),all(complete.cases(p)))
t.test(p$before,p$after,paired=TRUE,alternative="greater")
run(p$before-p$after,0)
sessionInfo()
