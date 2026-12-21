source("r/M10_module.R")
source("r/M10_practice.R")
k <- 0:5
print(data.frame(k,ways=choose(5,k),one=.2^k*.8^(5-k),mass=dbinom(k,5,.2),cdf=pbinom(k,5,.2)))
print(c(mean=5*.2,var=5*.2*.8,right=pbinom(2,5,.2,lower.tail=FALSE)))
print(data.frame(k,poisson=dpois(k,2),negative=dnbinom(k,size=2,mu=2)))
print(c(pois_tail=ppois(4,2,lower.tail=FALSE),nb_tail=pnbinom(4,size=2,mu=2,lower.tail=FALSE),nbvar=2+2^2/2))
print(c(mu=2*.6/.4,var=2*.6/.4^2,ways=choose(4,1),p=dnbinom(3,2,.4)))
k <- 0:4
print(data.frame(k,fav=choose(5,k)*choose(15,4-k),mass=dhyper(k,5,15,4),replacement=dbinom(k,4,.25)))
print(c(total=choose(20,4),first=5/20,second=4/19,after_other=5/19,
 mean=4*.25,binvar=4*.25*.75,hypvar=4*.25*.75*16/19))
stopifnot(abs(sum(dhyper(k,5,15,4))-1)<1e-10)
