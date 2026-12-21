source("r/M68_L1.R")
print(d)
print(cbind(w,wr,contribution=w*(d$effect-pooled)^2,omit=sapply(1:3,function(i)mean(d$effect[-i]))))
print(c(seCommon=sqrt(1/sum(w)),df=df))
