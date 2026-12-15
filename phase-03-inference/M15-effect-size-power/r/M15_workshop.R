values <- read.csv("data/measurements.csv")
a <- values$value[values$group == "A"]
b <- values$value[values$group == "B"]
df <- length(a)+length(b)-2
pooled <- sqrt(((length(a)-1)*var(a)+(length(b)-1)*var(b))/df)
d <- (mean(a)-mean(b))/pooled
g <- (1-3/(4*df-1))*d
events <- read.csv("data/events.csv")
pa <- mean(events$event[events$group=="A"])
pb <- mean(events$event[events$group=="B"])
rd <- pa-pb
rr <- pa/pb
or <- (pa/(1-pa))/(pb/(1-pb))
n <- ceiling(power.t.test(delta=d, sd=1, power=.8,
                         type="two.sample", alternative="two.sided", strict=TRUE)$n)
stopifnot(n==64, abs(or-12/7)<1e-9)
cat("L1:",d,g,"\nL2:",rd,rr,or,"\nL3:",n,"per group\n")
