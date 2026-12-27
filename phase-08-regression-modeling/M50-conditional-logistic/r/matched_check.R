library(survival)
p <- read.csv("data/M50_pairs.csv")
stopifnot(all(p$pairs>=0),all(p$pairs==floor(p$pairs)))
z <- p[rep(seq_len(nrow(p)),p$pairs),]
b <- sum(z$case_exposed>z$control_exposed)
cc <- sum(z$case_exposed<z$control_exposed)
n <- b+cc
test <- binom.test(b,n)
ci <- test$conf.int
print(c(total=nrow(z),same=nrow(z)-n,b=b,c=cc,n=n,q=b/n,OR=b/cc,
        reversed=cc/b,level=.95,alpha=.05,lower=ci[1],upper=ci[2],
        OR_low=ci[1]/(1-ci[1]),OR_high=ci[2]/(1-ci[2]),
        tail=sum(dbinom(0:cc,n,.5)),two_sided=test$p.value))
paired <- data.frame(id=rep(seq_len(nrow(z)),2),case=rep(1:0,each=nrow(z)),
                     exposure=c(z$case_exposed,z$control_exposed))
fit <- clogit(case~exposure+strata(id),data=paired)
print(summary(fit)$coefficients)
stopifnot(abs(exp(coef(fit))-b/cc)<1e-7,abs(2*pbinom(cc,n,.5)-test$p.value)<1e-10)
d <- read.csv("data/M50_sets.csv")
stopifnot(!anyNA(d),all(d$case %in% 0:1),all(d$exposed %in% 0:1))
sets <- split(d,d$set_id)
stopifnot(all(vapply(sets,function(g) nrow(g)==3 && sum(g$case)==1 && sum(g$exposed)==1,logical(1))))
fit <- clogit(case~exposed+strata(set_id),data=d)
print(summary(fit)$coefficients)
print(summary(fit)$conf.int)
lik <- function(beta) sum(vapply(sets,function(g) {
    eta <- beta*g$exposed
    sum(eta*g$case)-log(sum(exp(eta)))
},numeric(1)))
beta <- optimize(lik,c(-8,8),maximum=TRUE,tol=1e-10)$maximum
weights <- exp(beta*d$exposed)
prob <- weights/ave(weights,d$set_id,FUN=sum)
print(head(cbind(d,weights,prob),3))
print(tail(cbind(d,weights,prob),3))
print(c(cases=sum(d$case),exposed_cases=sum(d$case*d$exposed),
        null=lik(0),fitted=lik(beta),beta=beta,OR=exp(beta),
        null_prob=1/3,one_of_two=1/6,combined=2/6))
stopifnot(abs(beta-coef(fit))<1e-6,abs(lik(beta)-fit$loglik[2])<1e-8)
