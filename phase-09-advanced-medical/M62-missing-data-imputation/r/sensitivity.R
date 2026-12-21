source("r/M62_L1.R")
obs <- !is.na(d$y)
pr <- ave(as.numeric(obs),d$group)
print(cbind(d,pr,weight=obs/pr))
print(weighted.mean(d$y[obs],1/pr[obs]))
source("r/M62_L2.R")
print(mean(d$estimate)+c(-1,1)*qt(.975,df)*sqrt(total))
source("r/M62_L3.R")
fit <- lm(y~group,d)
X <- model.matrix(~group,d)
print(coef(fit))
print(c(sigma=sigma(fit),df=df.residual(fit)))
set.seed(6202)
M <- 500
draws <- replicate(M,{
  s <- sqrt(deviance(fit)/rchisq(1,df.residual(fit)))
  b <- coef(fit)+s*drop(t(chol(summary(fit)$cov.unscaled))%*%rnorm(2))
  y <- d$y
  y[missing] <- X[missing,]%*%b+rnorm(sum(missing),sd=s)
  y
})
stopifnot(all(draws[!missing,]==d$y[!missing]))
print(draws[,1:3])
print(M)
pool <- function(z){
  y <- draws+z*target
  q <- colMeans(y)
  u <- mean(apply(y,2,var))/nrow(y)
  b <- var(q)
  c(delta=z,estimate=mean(q),within=u,between=b,se=sqrt(u+(1+1/M)*b))
}
print(t(sapply(delta,pool)))
stopifnot(abs(pool(-3)["estimate"]-pool(0)["estimate"]+1)<1e-10)
