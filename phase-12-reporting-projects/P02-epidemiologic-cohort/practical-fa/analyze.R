# Run inside practical-fa. survival package required; not run in this environment.
library(survival)
d<-read.csv("../data/P02.csv")
stopifnot(nrow(d)==40,!anyNA(d),!anyDuplicated(d$id),all(d$time>0))
g<-aggregate(cbind(event,time)~exposure,d,sum)
print(g)
print(poisson.test(g$event[c(2,1)],g$time[c(2,1)]))
print(summary(survfit(Surv(time,event)~exposure,data=d),times=c(1,2)))
print(survdiff(Surv(time,event)~exposure,data=d))
